# Certificate search: does Kempe consistency on a ring of six imply a "maximum principle" for the quarter quantity
#   Q^(0)(E) >= sum_l lambda_l Q^(l)(E),  lambda >= 0, sum lambda <= 1 ?
# E = disc with ring h_0..h_5; D^(k) = E + chord h_{k-1}h_{k+1} (h_k becomes interior); Q^(k) = 3*good - bad of D^(k).
import itertools, sys
import numpy as np
from scipy.optimize import linprog
n=int(sys.argv[1]) if len(sys.argv)>1 else 6
def words(n):
    out=[]
    def rec(w):
        if len(w)==n:
            if w[0]!=w[-1]: out.append(tuple(w))
            return
        for c in range(4):
            if not w or w[-1]!=c: rec(w+[c])
    rec([]); return out
W=words(n); widx={w:i for i,w in enumerate(W)}
def canon(w):
    m={}; return tuple(m.setdefault(c,len(m)) for c in w)
classes=sorted(set(canon(w) for w in W)); cidx={c:i for i,c in enumerate(classes)}
def Q(w,k):   # coefficient of class of w in Q^(k)
    if w[(k-1)%n]==w[(k+1)%n]: return 0
    five=[w[i] for i in range(n) if i!=k]; s=len(set(five))
    return 3 if s==3 else -1
def noncrossing_partitions(m):
    # all non-crossing partitions of 0..m-1 (cyclic order)
    res=[]
    def rec(i,blocks):
        if i==m: res.append([tuple(b) for b in blocks]); return
        for bi,b in enumerate(blocks):
            # adding i to block b must not cross: no block has elements both inside (b[-1], i) and ... check directly
            nb=[list(x) for x in blocks]; nb[bi].append(i)
            if ok(nb): rec(i+1,nb)
        rec(i+1,[list(x) for x in blocks]+[[i]])
    def ok(blocks):
        for x in blocks:
            for y in blocks:
                if x is y: continue
                for a,b in itertools.combinations(x,2):
                    ins=[e for e in y if a<e<b]; outs=[e for e in y if e<a or e>b]
                    if ins and outs: return False
        return True
    rec(0,[]); return res
def runs_of(w):
    t=[0 if c<2 else 1 for c in w]
    if len(set(t))==1: return [list(range(n))],[t[0]]
    s=next(i for i in range(n) if t[i]!=t[i-1])
    runs=[];types=[]
    i=s
    while len(sum(runs,[]))<n:
        r=[i%n]; 
        while t[(i+1)%n]==t[i%n] and len(sum(runs,[]))+len(r)<n: i+=1; r.append(i%n)
        runs.append(r); types.append(t[r[0]]); i+=1
    return runs,types
def chain_structures(w):
    runs,types=runs_of(w)
    if len(runs)==1: return [[tuple(sorted(runs[0]))]]
    r=len(runs); res=[]
    # joint non-crossing partitions of the r runs, blocks monochromatic in type, with exactly r/2+1 blocks (planar-dual maximal)
    for p in noncrossing_partitions(r):
        if len(p)!=r//2+1: continue
        if any(len(set(types[i] for i in b))>1 for b in p): continue
        res.append([tuple(sorted(sum((runs[i] for i in b),[]))) for b in p])
    return res
def swap(w,pos):
    w=list(w)
    for i in pos: w[i]={0:1,1:0,2:3,3:2}[w[i]]
    return tuple(w)
orbits={}
for w in W:
    for ch in chain_structures(w):
        key=None; members=[]
        for S in itertools.product([0,1],repeat=len(ch)):
            pos=[i for b,s in zip(ch,S) if s for i in b]
            members.append(swap(w,pos))
        key=(frozenset(members),frozenset(ch))
        orbits[key]=members
print("ring",n,"words",len(W),"classes",len(classes),"orbits",len(orbits))
L=list(range(1,n))
nv=len(L)+len(W)
# variables: lambda_l (len L), z_w (free)
A_ub=[];b_ub=[]
for key,members in orbits.items():
    row=np.zeros(nv)
    for w in members: row[len(L)+widx[w]]-=1
    A_ub.append(row); b_ub.append(0)
row=np.zeros(nv); row[:len(L)]=1; A_ub.append(row); b_ub.append(float(sys.argv[2]) if len(sys.argv)>2 else 1.0)
A_eq=[];b_eq=[]
for c in classes:
    row=np.zeros(nv)
    for w in W:
        if canon(w)==c: row[len(L)+widx[w]]=1
    for li,l in enumerate(L): row[li]=Q(c,l)
    A_eq.append(row); b_eq.append(Q(c,0))
cost=np.zeros(nv); cost[:len(L)]=1
bounds=[(0,None)]*len(L)+[(None,None)]*len(W)
res=linprog(cost,A_ub=np.array(A_ub),b_ub=b_ub,A_eq=np.array(A_eq),b_eq=b_eq,bounds=bounds,method="highs")
print("status",res.status,res.message)
if res.status==0:
    print("min sum lambda =",res.fun); print("lambda:",[round(x,6) for x in res.x[:len(L)]])
