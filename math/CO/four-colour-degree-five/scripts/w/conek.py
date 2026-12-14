import sys, math, itertools, numpy as np
from fractions import Fraction
from scipy.optimize import linprog
fn=sys.argv[1]; K=int(sys.argv[2])
# all canonical ring patterns
def pats(K):
    out=[]
    def rec(p,mx):
        if len(p)==K:
            if p[-1]!=p[0]: out.append(tuple(p))
            return
        for c in range(min(mx+1,3)+1):
            if c!=p[-1]: rec(p+[c],max(mx,c))
    rec([0],0); return out
PT=pats(K); idx={p:i for i,p in enumerate(PT)}
def canon(p):
    mp={};o=[]
    for c in p:
        if c not in mp: mp[c]=len(mp)
        o.append(mp[c])
    return tuple(o)
syms=[]
for r in range(K):
    for f in (0,1):
        perm=[idx[canon(tuple(p[(r+(-i if f else i))%K] for i in range(K)))] for p in PT]
        syms.append(perm)
vec=set(); src={}
for l in open(fn):
    a=l.split('|'); n=int(a[0]); v=[0]*len(PT)
    for t in a[2].split():
        s,c=t.split(':'); v[idx[tuple(int(ch) for ch in s)]]=int(c)
    g=math.gcd(*v)
    if g==0: continue
    v=tuple(x//g for x in v)
    for perm in syms:
        w=[0]*len(PT)
        for i,j in enumerate(perm): w[j]=v[i]
        w=tuple(w)
        if w not in vec: vec.add(w); src[w]=(n,a[3].strip() if perm is syms[0] else None)
V=sorted(vec,key=lambda w:(src[w][0],w)); M=np.array(V,dtype=float)
print("classes",len(PT),"distinct vectors",len(V),"rank",np.linalg.matrix_rank(M))
def incone(E,v):
    if not E: return False
    A=np.array(E,dtype=float).T
    r=linprog(np.zeros(A.shape[1]),A_eq=A,b_eq=np.array(v,dtype=float),bounds=(0,None),method='highs')
    return r.status==0
E=[]
for v in V:          # ordered by n: small graphs first
    if not incone(E,v): E.append(v)
# prune
ch=True
while ch:
    ch=False
    for v in list(E):
        R=[e for e in E if e!=v]
        if incone(R,v): E=R; ch=True
print("extreme rays in data:",len(E))
from collections import Counter
orb=lambda v: min(tuple(v[perm.index(j)] if False else 0 for j in range(len(v))) for perm in syms) 
def orbit_rep(v):
    best=None
    for perm in syms:
        w=[0]*len(v)
        for i,j in enumerate(perm): w[j]=v[i]
        w=tuple(w)
        if best is None or w<best: best=w
    return best
reps=Counter(orbit_rep(v) for v in E)
print("orbit classes of extreme rays:",len(reps)," by n of first source:",sorted(Counter(min(src[w][0] for w in E if orbit_rep(w)==r) for r in reps).items()))
import pickle; pickle.dump((PT,E,src,reps),open(f"ext{K}.pkl","wb"))

for r,c in sorted(reps.items(),key=lambda t:min(src[w][0] for w in E if orbit_rep(w)==t[0])):
    n0=min(src[w][0] for w in E if orbit_rep(w)==r)
    print("n=%d orbit=%d"%(n0,c)," ".join("%s:%d"%("".join(map(str,PT[i])),x) for i,x in enumerate(r) if x))
