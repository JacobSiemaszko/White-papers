# K_d: Kempe cone B_d plus the pentagon inequality (Dvorak-Lidicky Conj. 9) imposed on every 5-legged
# tangle obtained by merging adjacent legs with a trivalent vertex. Test the 2^(3-d) fraction law on it by LP.
import itertools, sys, numpy as np, scipy.sparse as sp
from scipy.optimize import linprog
from bd import setup, ext
S={d:setup(d) for d in range(3,9)}
PI={d:{p:i for i,p in enumerate(S[d][0])} for d in S}
class LP:
    def __init__(s): s.n=0; s.eq=[]; s.ub=[]
    def new(s,k): a=s.n; s.n+=k; return a
def member(lp,d,xrows,use_pent=True,depth=0):
    # xrows: list (index by psi_d) of dict var->coef giving x(psi)
    psis,sig,rows=S[d]; y0=lp.new(len(sig))
    for t,r in enumerate(rows):
        for k in range(3):
            e=dict(xrows[t])
            for sgn in r[k]: e[y0+sgn]=e.get(y0+sgn,0)-1
            lp.eq.append(e)
    if d==5:
        if use_pent:
            e={}
            for t,p in enumerate(psis):
                w=-3 if ext(p)>0 else 1      # sum_bad - 3 sum_good <= 0
                for v,c in xrows[t].items(): e[v]=e.get(v,0)+w*c
            lp.ub.append(e)
        return
    if d<5: return
    for p in range(d):
        new=[dict() for _ in S[d-1][0]]
        for t,psi in enumerate(psis):
            a,b=psi[p],psi[(p+1)%d]
            if a==b: continue
            c=6-a-b
            if p<d-1: q=psi[:p]+(c,)+psi[p+2:]
            else: q=(c,)+psi[1:d-1]     # merge last and first: new leg placed first
            u=PI[d-1][q]
            for v,cf in xrows[t].items(): new[u][v]=new[u].get(v,0)+cf
        member(lp,d-1,new,use_pent,depth+1)
def run(d,use_pent=True):
    lp=LP(); psis=S[d][0]; x0=lp.new(len(psis))
    member(lp,d,[{x0+t:1} for t in range(len(psis))],use_pent)
    def mat(L):
        r=[];c=[];v=[]
        for i,e in enumerate(L):
            for k,val in e.items(): r.append(i);c.append(k);v.append(val)
        return sp.csr_matrix((v,(r,c)),shape=(len(L),lp.n))
    Aeq=sp.vstack([mat(lp.eq),sp.csr_matrix((np.ones(len(psis)),(np.zeros(len(psis),int),np.arange(x0,x0+len(psis)))),shape=(1,lp.n))])
    beq=np.zeros(len(lp.eq)+1); beq[-1]=1
    c=np.zeros(lp.n)
    for t,p in enumerate(psis): c[x0+t]=(1 if ext(p)>0 else 0)-2.0**(3-d)
    kw={}
    if lp.ub: kw=dict(A_ub=mat(lp.ub),b_ub=np.zeros(len(lp.ub)))
    r=linprog(c,A_eq=Aeq,b_eq=beq,bounds=(0,None),method='highs',**kw)
    return r.fun,lp.n,len(lp.eq),len(lp.ub),r
if __name__=="__main__":
    for d in range(5,int(sys.argv[1])+1):
        for up in (False,True):
            f,n,ne,nu,r=run(d,up)
            print("d=%d %-28s vars=%d eqs=%d ineqs=%d   min[ext fraction - 2^(3-d)] = %+.8f"%(d,"Kempe + pentagon conj." if up else "Kempe only (B_d)",n,ne,nu,f),flush=True)
