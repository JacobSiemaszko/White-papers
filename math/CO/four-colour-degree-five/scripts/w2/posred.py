# Positive reducibility.  A filling K of a d-ring has an extension vector e_K (number of ways each ring colouring extends inside).
# If e_K is a NON-NEGATIVE combination of extension vectors of fillings with fewer interior vertices, then for every planar map
#     P(T,4) = sum_F lambda_F * P(T_F,4),   lambda_F >= 0,  T_F smaller planar maps
# -- a recursion with plus signs only, like the one that proves the 5-colour theorem.  Degree 3 and 4 vertices have this property;
# a single degree-5 vertex does not.  Question: which larger configurations do?
import sys, subprocess, itertools, math, numpy as np
from collections import defaultdict
from scipy.optimize import linprog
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
PT={K:pats(K) for K in range(2,8)}; IDX={K:{p:i for i,p in enumerate(PT[K])} for K in PT}
def extvec(K,N,m):
    # N: adjacency lists on 0..m-1, ring = 0..K-1 in cyclic order
    v=[0]*len(PT[K]); col=[-1]*m
    def rec(i,mx):
        if i==m:
            r=tuple(col[:K]); 
            if canon(r)==r: v[IDX[K][r]]+=1
            return
        used={col[u] for u in N[i] if u<i}
        if i<K:
            for c in range(min(mx+1,3)+1):
                if c not in used: col[i]=c; rec(i+1,max(mx,c)); col[i]=-1
        else:
            for c in range(4):
                if c not in used: col[i]=c; rec(i+1,mx); col[i]=-1
    rec(0,-1); return tuple(v)
def norm(v):
    g=math.gcd(*v); return tuple(x//g for x in v) if g else None
SIMPLE=defaultdict(dict)     # (K,m) -> {vector: description}
def load_simple(K,mmax):
    for m in range(0,mmax+1):
        n=K+m+1
        if n<4: continue
        out=subprocess.run(["/home/claude/bin_plantri","-a",str(n)],capture_output=True,text=True).stdout.strip().split("\n")
        for line in out:
            if not line: continue
            nn,rest=line.split(); nn=int(nn); rot=[[ord(c)-97 for c in s] for s in rest.split(",")]
            for v in range(nn):
                if len(rot[v])!=K: continue
                ring=rot[v]; keep=ring+[u for u in range(nn) if u!=v and u not in ring]; idx={u:i for i,u in enumerate(keep)}
                N=[sorted(idx[w] for w in rot[u] if w!=v) for u in keep]
                e=norm(extvec(K,N,len(keep)))
                if e is None: continue
                degs=tuple(sorted(len(N[i]) for i in range(K,len(keep))))
                # all rotations/reflections are produced automatically because plantri lists one embedding; add symmetric images
                for r in range(K):
                    for f in (0,1):
                        w=[0]*len(e)
                        for i,p in enumerate(PT[K]):
                            q=canon(tuple(p[(r+(-t if f else t))%K] for t in range(K))); w[IDX[K][q]]=e[i]
                        SIMPLE[(K,m)].setdefault(tuple(w),(degs,line,v))
ALL=defaultdict(dict)        # (K,m) -> vectors incl. pinched fillings
def build(Kmax,mmax):
    ALL[(2,0)][(1,)]="edge"; ALL[(3,0)][(1,)]="triangle"
    for K in range(4,Kmax+1):
        load_simple(K,mmax)
        for m in range(0,mmax+1):
            for v,d in SIMPLE[(K,m)].items(): ALL[(K,m)][v]=("simple",)+d
            for i in range(K):
                for j in range(i+2,K):
                    d1=j-i; d2=K-d1
                    if d2<2: continue
                    for m1 in range(0,m+1):
                        for v1 in ALL[(d1,m1)]:
                            for v2 in ALL[(d2,m-m1)]:
                                w=[0]*len(PT[K])
                                for t,p in enumerate(PT[K]):
                                    if p[i]!=p[j]: continue
                                    a=canon(p[i:j]); b=canon(p[j:]+p[:i])
                                    if a in IDX[d1] and b in IDX[d2]: w[t]=v1[IDX[d1][a]]*v2[IDX[d2][b]]
                                w=norm(w)
                                if w: ALL[(K,m)].setdefault(w,("pinch",i,j))
def incone(E,v):
    A=np.array(E,dtype=float).T
    r=linprog(np.zeros(A.shape[1]),A_eq=A,b_eq=np.array(v,dtype=float),bounds=(0,None),method='highs')
    return r.status==0
if __name__=="__main__":
    Kmax=int(sys.argv[1]); mmax=int(sys.argv[2]); build(Kmax,mmax)
    for K in range(4,Kmax+1):
        for m in range(1,mmax+1):
            smaller=[v for mm in range(0,m) for v in ALL[(K,mm)]]
            res=defaultdict(lambda:[0,0])
            for v,(degs,line,vv) in SIMPLE[(K,m)].items():
                ok=incone(smaller,v); res[degs][0 if ok else 1]+=1
            tot=sum(a+b for a,b in res.values())
            if tot==0: continue
            print("ring %d, %d interior vertices: %d fillings (with symmetric copies); smaller generators: %d"%(K,m,tot,len(smaller)))
            for degs in sorted(res): print("     interior degrees %-16s positively reducible: %4d   NOT: %4d"%(degs,res[degs][0],res[degs][1]))
