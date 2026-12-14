# Annular block-count (Kempe) cone for a planar cubic tangle with KO outer legs and KI inner legs (around a hole),
# and the test: do the quarter laws for all smaller fillings of the hole + Kempe consistency force the law for a given filling?
import itertools, sys, time, numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
from functools import lru_cache

@lru_cache(None)
def nc_linear(pts):
    pts=list(pts)
    if not pts: return [()]
    out=[]; a=pts[0]
    for t in range(1,len(pts),2):
        for L in nc_linear(tuple(pts[1:t])):
            for R in nc_linear(tuple(pts[t+1:])): out.append(((a,pts[t]),)+L+R)
    return out
def through_sets(pts,t):
    # subsets of size t of cyclically ordered pts with even number of points in every cyclic gap
    n=len(pts); res=[]
    for idx in itertools.combinations(range(n),t):
        ok=True
        for k in range(t):
            gap=(idx[(k+1)%t]-idx[k]-1)%n if t>1 else n-1
            if gap%2: ok=False;break
        if ok: res.append(idx)
    return res
def gaps(pts,idx):
    n=len(pts); t=len(idx); out=[]
    for k in range(t):
        a=idx[k]; b=idx[(k+1)%t] if t>1 else idx[k]
        g=[]; i=(a+1)%n
        while i!=b:
            g.append(pts[i]); i=(i+1)%n
        out.append(tuple(g))
    return out
@lru_cache(None)
def ann_matchings(Ao,Ai):
    Ao=list(Ao); Ai=list(Ai); res=[]
    for t in range(0,min(len(Ao),len(Ai))+1):
        if (len(Ao)-t)%2 or (len(Ai)-t)%2: continue
        if t==0:
            for Mo in nc_linear(tuple(Ao)):
                for Mi in nc_linear(tuple(Ai)): res.append(tuple(sorted(Mo+Mi)))
            continue
        for io in through_sets(Ao,t):
            go=gaps(Ao,io)
            lo=[nc_linear(g) for g in go]
            for ii in through_sets(Ai,t):
                gi=gaps(Ai,ii); li=[nc_linear(g) for g in gi]
                for r in range(t):
                    thr=tuple((Ao[io[k]],Ai[ii[(k+r)%t]]) for k in range(t))
                    for combo in itertools.product(*(lo+li)):
                        M=thr+tuple(p for part in combo for p in part)
                        res.append(tuple(sorted(M)))
    return res

def build(KO,KI):
    d=KO+KI
    psis=[p for p in itertools.product((1,2,3),repeat=d) if (p.count(1)-p.count(2))%2==0 and (p.count(2)-p.count(3))%2==0]
    pid={p:i for i,p in enumerate(psis)}
    sig={}; rows=[[],[],[]]; cols=[[],[],[]]
    for t,p in enumerate(psis):
        for k,(i,j) in enumerate(((1,2),(1,3),(2,3))):
            Ao=tuple(u for u in range(KO) if p[u] in (i,j)); Ai=tuple(u for u in range(KO,d) if p[u] in (i,j))
            for M in ann_matchings(Ao,Ai):
                key=(k,Ao,Ai,M,tuple(p[a]==p[b] for a,b in M))
                if key not in sig: sig[key]=len(sig)
                rows[k].append(t); cols[k].append(sig[key])
    n=len(sig)
    X=[sp.csr_matrix((np.ones(len(rows[k])),(rows[k],cols[k])),shape=(len(psis),n)) for k in range(3)]
    return psis,X,n
def ringcols(legs):
    s=0; out=[0]
    for v in legs: s^=v; out.append(s)
    return out     # len+1 entries; closed iff out[-1]==0
def ext(legs):
    c=ringcols(legs)
    if c[-1]!=0: return 0
    return 4-len(set(c[:-1]))
if __name__=='__main__':
    t0=time.time()
    KO,KI=5,5
    psis,X,n=build(KO,KI)
    print('precolourings',len(psis),'signature variables',n,'time %.1fs'%(time.time()-t0),flush=True)
    # weights
    def wout(p):
        c=ringcols(p[:KO])
        if c[-1]!=0: return 0.0
        return 3.0 if ext(p[:KO])>0 else -1.0
    def closed_in(p): return ringcols(p[KO:])[-1]==0
    fill={}
    fill['wheel']=lambda q: 1.0 if ext(q)>0 else 0.0
    for k in range(5):
        fill['e%d'%k]=(lambda k: lambda q: 1.0 if (ringcols(q)[-1]==0 and q[(k-1)%5]==q[k]) else 0.0)(k)
        fill['fan%d'%k]=(lambda i: lambda q: 1.0 if (ringcols(q)[-1]==0 and q[i]!=q[(i+1)%5] and q[(i+3)%5]!=q[(i+4)%5]) else 0.0)(k)
    vec={name:np.array([wout(p)*f(p[KO:]) for p in psis]) for name,f in fill.items()}
    # sanity: wheel = e_i + e_{i+2} + e_{i+3} - fan_i as functions of inner colouring
    for i in range(5):
        lhs=np.array([fill['wheel'](p[KO:]) for p in psis]); rhs=np.array([fill['e%d'%i](p[KO:])+fill['e%d'%((i+2)%5)](p[KO:])+fill['e%d'%((i+3)%5)](p[KO:])-fill['fan%d'%i](p[KO:]) for p in psis])
        assert np.allclose(lhs,rhs), i
    print('identity wheel = e_i+e_{i+2}+e_{i+3}-fan_i checked',flush=True)
    A_eq=sp.vstack([X[0]-X[1],X[0]-X[2],sp.csr_matrix(np.ones((1,len(psis))))@X[0]]).tocsr()
    b_eq=np.zeros(A_eq.shape[0]); b_eq[-1]=1.0
    names=[k for k in vec if k!='wheel']
    A_ub=sp.vstack([sp.csr_matrix(-vec[k][None,:])@X[0] for k in names]).tocsr(); b_ub=np.zeros(len(names))
    obj=np.asarray(sp.csr_matrix(vec['wheel'][None,:])@X[0].todense()).ravel() if False else (X[0].T@vec['wheel'])
    res=linprog(obj,A_ub=A_ub,b_ub=b_ub,A_eq=A_eq,b_eq=b_eq,bounds=(0,None),method='highs')
    print('status',res.status,res.message)
    print('min of Q(C[wheel]) subject to Kempe consistency on the annulus and Q(C[Y])>=0 for Y in e_k, fan_k :  %.6f'%res.fun,' [%.0fs]'%(time.time()-t0))
    np.save('sol55.npy',res.x)
