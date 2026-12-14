# Is the simple family F_d = (Kempe cone B_d) + (fraction law at d) closed under merging two adjacent legs (d -> d-1)?
import numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
from bd import setup, ext
def test(d):
    psis,sig,rows=setup(d); q,_,_=setup(d-1); QI={p:i for i,p in enumerate(q)}
    n=len(sig); X=np.zeros((len(psis),n)); Aeq=[]
    for t,r in enumerate(rows):
        for s in r[0]: X[t,s]+=1
        for o in r[1:]:
            row=np.zeros(n)
            for s in r[0]: row[s]+=1
            for s in o: row[s]-=1
            Aeq.append(row)
    law=np.array([(1 if ext(p)>0 else 0)-2.0**(3-d) for p in psis])@X      # must be >= 0
    Y=np.zeros((len(q),len(psis)))
    for t,p in enumerate(psis):
        a,b=p[0],p[1]
        if a!=b: Y[QI[(6-a-b,)+p[2:]],t]+=1
    lawm=np.array([(1 if ext(p)>0 else 0)-2.0**(4-d) for p in q])@Y@X
    Aeq.append((Y@X).sum(axis=0)); beq=np.zeros(len(Aeq)); beq[-1]=1
    r=linprog(lawm,A_eq=np.array(Aeq),b_eq=beq,A_ub=-law[None,:],b_ub=[0],bounds=(0,None),method='highs')
    return r.fun
for d in (5,6,7): print("merge %d->%d: min of [law_%d on merged tangle] over F_%d = %+.6f"%(d,d-1,d-1,d,test(d)))
