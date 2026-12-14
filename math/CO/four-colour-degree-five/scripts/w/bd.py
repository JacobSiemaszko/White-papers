# Block-count (Kempe) cone B_d for planar cubic tangles with d legs, and LP tests on it.
import itertools, sys, numpy as np
from fractions import Fraction
from scipy.optimize import linprog
def ncm(A):
    A=list(A)
    if not A: return [()]
    out=[]; a=A[0]
    for t in range(1,len(A),2):
        for L in ncm(A[1:t]):
            for R in ncm(A[t+1:]): out.append(((a,A[t]),)+L+R)
    return out
def setup(d):
    psis=[p for p in itertools.product((1,2,3),repeat=d) if (p.count(1)-p.count(2))%2==0 and (p.count(2)-p.count(3))%2==0]
    sig={}
    def sid(A,M,par):
        k=(A,M,par)
        if k not in sig: sig[k]=len(sig)
        return sig[k]
    rows=[]  # for each psi, three lists of signature ids
    for p in psis:
        r=[]
        for (i,j) in ((1,2),(1,3),(2,3)):
            A=tuple(t for t in range(d) if p[t] in (i,j))
            r.append([sid(A,M,tuple(p[a]==p[b] for a,b in M)) for M in ncm(A)])
        rows.append(r)
    return psis,sig,rows
def ext(p):
    # number of extensions into a d-face: 4-|partial sums| in Z2^2 ; colours 1,2,3 as nonzero elements
    s=0; S={0}
    for v in p[:-1]:
        s^=v; S.add(s)
    return 4-len(S)
def lp(d,obj):
    psis,sig,rows=setup(d); n=len(sig)
    Aeq=[];beq=[]
    X=np.zeros((len(psis),n))
    for t,r in enumerate(rows):
        for s in r[0]: X[t,s]+=1
        for other in r[1:]:
            row=np.zeros(n)
            for s in r[0]: row[s]+=1
            for s in other: row[s]-=1
            Aeq.append(row);beq.append(0)
    c=np.array([obj(p) for p in psis],dtype=float)@X
    Aeq.append(X.sum(axis=0));beq.append(1)
    r=linprog(c,A_eq=np.array(Aeq),b_eq=np.array(beq),bounds=(0,None),method='highs')
    return r.fun, len(psis), n, (X@r.x if r.status==0 else None), psis
if __name__=="__main__":
    for d in range(3,9):
        f=Fraction(1,2**(d-3))
        val,np_,ns,x,psis=lp(d,lambda p:(1 if ext(p)>0 else 0)-float(f))
        print("d=%d precolourings=%d signatures=%d  min over B_d of [extendable fraction - 2^(3-d)] = %.6f"%(d,np_,ns,val))
