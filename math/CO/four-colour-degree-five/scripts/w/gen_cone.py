import sys, math, itertools, numpy as np, pickle
from fractions import Fraction
from scipy.optimize import linprog
import cdd
def pats(K):
    out=[]
    def rec(p,mx):
        if len(p)==K:
            if p[-1]!=p[0]: out.append(tuple(p))
            return
        for c in range(min(mx+1,3)+1):
            if c!=p[-1]: rec(p+[c],max(mx,c))
    rec([0],0); return out
def canon(p):
    mp={};o=[]
    for c in p:
        if c not in mp: mp[c]=len(mp)
        o.append(mp[c])
    return tuple(o)
PT={K:pats(K) for K in range(2,9)}; IDX={K:{p:i for i,p in enumerate(PT[K])} for K in PT}
def syms(K):
    S=[]
    for r in range(K):
        for f in (0,1):
            S.append([IDX[K][canon(tuple(p[(r+(-i if f else i))%K] for i in range(K)))] for p in PT[K]])
    return S
def orbit(v,K):
    out=set()
    for perm in syms(K):
        w=[0]*len(v)
        for i,j in enumerate(perm): w[j]=v[i]
        out.add(tuple(w))
    return out
def norm(v):
    g=math.gcd(*v); return tuple(x//g for x in v) if g else None
def incone(E,v):
    if not E: return False
    A=np.array(E,dtype=float).T
    r=linprog(np.zeros(A.shape[1]),A_eq=A,b_eq=np.array(v,dtype=float),bounds=(0,None),method='highs')
    return r.status==0
def prune(E):
    E=list(dict.fromkeys(E)); ch=True
    while ch:
        ch=False
        for v in list(E):
            R=[e for e in E if e!=v]
            if incone(R,v): E=R; ch=True; 
    return E
def load(fn,K):
    out={}
    for l in open(fn):
        a=l.split('|'); n=int(a[0]); v=[0]*len(PT[K])
        for t in a[2].split():
            s,c=t.split(':'); v[IDX[K][tuple(int(ch) for ch in s)]]=int(c)
        v=norm(v)
        if v and (v not in out or out[v][0]>n): out[v]=(n,a[3].strip())
    return out
G={2:{(1,):"edge"},3:{(1,):"triangle"}}
def pinches(K):
    out={}
    for i in range(K):
        for j in range(i+2,K):
            d1=j-i; d2=K-d1
            if d2<2: continue
            for v1,n1 in G[d1].items():
                for v2,n2 in G[d2].items():
                    w=[0]*len(PT[K])
                    for t,p in enumerate(PT[K]):
                        if p[i]!=p[j]: continue
                        a=canon(p[i:j]); b=canon(p[j:]+p[:i])
                        if a in IDX[d1] and b in IDX[d2]: w[t]=v1[IDX[d1][a]]*v2[IDX[d2][b]]
                    w=norm(w)
                    if w: out[w]="pinch(%d,%d)[%s|%s]"%(i,j,n1,n2)
    return out
for K in range(4,int(sys.argv[1])+1):
    data=load("r%d.txt"%K,K)
    E=dict(pinches(K)); atoms=[]
    for v,(n,faces) in sorted(data.items(),key=lambda t:(t[1][0],t[0])):
        if v in E: continue
        if not incone(list(E),v):
            for w in orbit(v,K): E.setdefault(w,"atom n=%d"%n)
            atoms.append((n,v,faces))
    rays=prune(list(E))
    G[K]={v:E[v] for v in rays}
    from collections import Counter
    kinds=Counter(("atom" if G[K][v].startswith("atom") else "pinch") for v in rays)
    print("K=%d classes=%d data=%d rank=%d  extreme rays=%d %s  atoms added (orbit reps): %s"%(K,len(PT[K]),len(data),np.linalg.matrix_rank(np.array(rays,dtype=float)),len(rays),dict(kinds),[(n,) for n,_,_ in atoms]))
    mat=cdd.matrix_from_array([[0]+list(r) for r in rays],rep_type=cdd.RepType.GENERATOR)
    H=cdd.copy_inequalities(cdd.polyhedron_from_matrix(mat))
    lin=set(H.lin_set); rows=[[Fraction(x) for x in r[1:]] for r in H.array]
    fac=[r for t,r in enumerate(rows) if t not in lin]
    nonneg=[r for r in fac if sum(1 for x in r if x!=0)==1]
    print("   equalities=%d facets=%d of which single-coordinate nonnegativity=%d"%(len(lin),len(fac),len(nonneg)))
    pickle.dump((PT[K],rays,G[K],rows,lin,atoms),open("cone%d.pkl"%K,"wb"))
