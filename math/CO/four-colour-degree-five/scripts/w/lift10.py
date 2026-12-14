# Item 2 test: lift the 5-legged piece to its 10-legged core (remove the five boundary vertices), impose all
# Kempe-chain constraints there (this sees how chains of one colour pair pass the legs of the third colour),
# then merge back. Can the extendable fraction at the pentagon still be 0 (the Petersen-type ray)?
import itertools, sys, time, numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
from bd import setup, ext
def kempe_lp(d):
    psis,sig,rows=setup(d); n=len(sig)
    r=[];c=[];v=[]; e=0
    Xr=[];Xc=[]
    for t,rw in enumerate(rows):
        for s in rw[0]: Xr.append(t);Xc.append(s)
        for o in rw[1:]:
            for s in rw[0]: r.append(e);c.append(s);v.append(1.0)
            for s in o: r.append(e);c.append(s);v.append(-1.0)
            e+=1
    X=sp.csr_matrix((np.ones(len(Xr)),(Xr,Xc)),shape=(len(psis),n))
    Aeq=sp.csr_matrix((v,(r,c)),shape=(e,n))
    return psis,n,X,Aeq
def run(k):          # k = number of legs whose end vertex is removed (k=5 -> 10 legs)
    d=5+k; t0=time.time()
    psis,n,X,Aeq=kempe_lp(d)
    p5,_,_=setup(5); I5={p:i for i,p in enumerate(p5)}
    Mr=[];Mc=[]
    for t,p in enumerate(psis):
        q=[];ok=True;i=0
        for leg in range(5):
            if leg<k:
                a,b=p[i],p[i+1]; i+=2
                if a==b: ok=False;break
                q.append(6-a-b)
            else:
                q.append(p[i]); i+=1
        if ok: Mr.append(I5[tuple(q)]);Mc.append(t)
    Mg=sp.csr_matrix((np.ones(len(Mr)),(Mr,Mc)),shape=(len(p5),len(psis)))
    x5=Mg@X
    good=np.array([1.0 if ext(p)>0 else 0.0 for p in p5])
    obj=good@x5
    tot=sp.csr_matrix(np.ones(len(p5))@x5)
    A=sp.vstack([Aeq,tot]); b=np.zeros(A.shape[0]); b[-1]=1
    res=linprog(np.asarray(obj).ravel(),A_eq=A,b_eq=b,bounds=(0,None),method='highs')
    print("legs lifted=%d (ring %d): precolourings=%d signatures=%d  min extendable fraction at pentagon = %.6f   [%.0fs]"%(k,d,len(psis),n,res.fun,time.time()-t0),flush=True)
for k in range(0,int(sys.argv[1])+1): run(k)
