# q-law:  L_d(lambda) = (lambda-2)^(d-3) P(T,lambda) - (lambda-3)^(d-2) P(T-v,lambda)   (>= 0 ?  coefficientwise in x = lambda-4 ?)
# P(T-v) = sum c_{k,r} (lambda)_k ;  P(T) = sum c_{k,r} (lambda)_k (lambda - r)
import sys
import numpy as np
def polymul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def polyadd(a,b,s=1):
    r=[0]*max(len(a),len(b))
    for i,x in enumerate(a): r[i]+=x
    for i,y in enumerate(b): r[i]+=s*y
    return r
def powp(p,e):
    r=[1]
    for _ in range(e): r=polymul(r,p)
    return r
FC={}
def fall(k):          # (lambda)_k in x = lambda-4 :  (x+4)(x+3)...(x+5-k)
    if k not in FC:
        r=[1]
        for t in range(k): r=polymul(r,[4-t,1])
        FC[k]=r
    return FC[k]
def ev(p,x): return sum(c*x**i for i,c in enumerate(p))
def divexact(p,q):    # exact polynomial division (ascending coefficient lists), q monic-ish
    p=p[:]; out=[0]*(len(p)-len(q)+1)
    for i in range(len(out)-1,-1,-1):
        c=p[i+len(q)-1]//q[-1]; assert c*q[-1]==p[i+len(q)-1]; out[i]=c
        for j,y in enumerate(q): p[i+j]-=c*y
    assert all(z==0 for z in p); return out
from collections import defaultdict
st=defaultdict(lambda: dict(cases=0,neg_at_int=0,neg_coef=0,neg_coef_reduced=0,pos_root=0))
ex={}
for line in sys.stdin:
    h,t=line.split('|'); n,v,d=map(int,h.split()); a=list(map(int,t.split()))
    PD=[0]; PT=[0]
    for i in range(0,len(a),3):
        k,r,c=a[i:i+3]; f=[c*z for z in fall(k)]
        PD=polyadd(PD,f); PT=polyadd(PT,polymul(f,[4-r,1]))
    L=polyadd(polymul(powp([2,1],d-3),PT),polymul(powp([1,1],d-2),PD),-1)
    s=st[d]; s['cases']+=1
    if any(ev(L,x)<0 for x in range(0,8)): s['neg_at_int']+=1
    if any(c<0 for c in L): s['neg_coef']+=1
    # remove the trivial factor and the golden factor lambda^2-3lambda+1 = x^2+5x+5 ; lambda(lambda-1)(lambda-2)(lambda-3) = (x+4)(x+3)(x+2)(x+1)
    R=L
    for q in ([4,1],[3,1],[2,1],[5,5,1]): R=divexact(R,q)
    while len(R)>1 and R[-1]==0: R.pop()
    if any(c<0 for c in R):
        s['neg_coef_reduced']+=1
        if d not in ex: ex[d]=(n,v,R)
    if len(R)>1:
        rr=[z.real for z in np.roots(R[::-1]) if abs(z.imag)<1e-9]
        if rr and max(rr)>1e-7: s['pos_root']+=1
for d in sorted(st): print("d=%d"%d,st[d], "example with negative coefficient:",ex.get(d))
