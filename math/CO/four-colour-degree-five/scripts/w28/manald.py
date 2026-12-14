# M^(d)(lambda) = Bhat_{d-1} - C(d-2,2) * epshat_d, in powers of x = lambda - 4.
import sys
from math import comb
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
def fall(shift,j):
    r=[1]
    for t in range(j): r=polymul(r,[shift-t,1])
    return r
st=dict(cases=0,neg_coef=0,neg_const=0,pos_root=0); mn=None; exs=[]; mismatch=0
for line in sys.stdin:
    h,t=line.split('|'); n,v,d,bad,g3,a2=map(int,h.split()); a=list(map(int,t.split()))
    B=[0];E=[0]
    for i in range(len(a)//2):
        k=3+i; e,b=a[2*i],a[2*i+1]
        if k>=d-1 and b: B=polyadd(B,[b*c for c in fall(-(d-5),k-(d-1))])
        if k>=d and e: E=polyadd(E,[e*c for c in fall(-(d-4),k-d)])
    M=polyadd(B,[comb(d-2,2)*c for c in E],-1)
    while len(M)>1 and M[-1]==0: M.pop()
    st['cases']+=1
    if any(c<0 for c in M):
        st['neg_coef']+=1
        if len(exs)<4: exs.append((n,v,M))
    if M[0]<0: st['neg_const']+=1
    if d==6:
        # predicted: 10*M(4) = 7*g3 - bad - 40*a   (unlabelled counts; a = 2-coloured ring)
        if 10*M[0]!=7*g3-bad-40*a2: mismatch+=1
    if d==5 and M[0]*5!=3*g3-bad: mismatch+=1
    if len(M)>1:
        rr=[r.real for r in np.roots(M[::-1]) if abs(r.imag)<1e-9]
        if rr and max(rr)>1e-9: st['pos_root']+=1
    if mn is None or M[0]<mn[0]: mn=(M[0],n,v,M)
print(st,"formula mismatches:",mismatch); print("smallest constant term:",mn)
for e in exs: print("  negative coefficient example:",e)
