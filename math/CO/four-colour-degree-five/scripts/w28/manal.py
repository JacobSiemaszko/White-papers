# M_D(lambda) = Bhat - 3*epshat as a polynomial in x = lambda - 4.
# Bhat = sum_k B_k (x)_{k-4},  epshat = sum_k e_k (x-1)_{k-5},  Ghat = sum_k G_k (x+1)_{k-3}   ((y)_j falling factorial)
import sys
from fractions import Fraction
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
def fall(shift,j):   # (x+shift)_j as polynomial in x
    r=[1]
    for t in range(j): r=polymul(r,[shift-t,1])
    return r
def ev(p,x): return sum(c*x**i for i,c in enumerate(p))
stats=dict(cases=0,neg_coef=0,neg_real=0,idfail=0); worst=None; minroot=-1e9; examples=[]
for line in sys.stdin:
    h,t=line.split('|'); n,v=map(int,h.split()); a=list(map(int,t.split())); ks=range(3,3+len(a)//3)
    B=[0];E=[0];G=[0]
    for i,k in enumerate(ks):
        e,b,g=a[3*i:3*i+3]
        if k>=4 and b: B=polyadd(B,[b*c for c in fall(0,k-4)])
        if k>=5 and e: E=polyadd(E,[e*c for c in fall(-1,k-5)])
        if g: G=polyadd(G,[g*c for c in fall(1,k-3)])
    M=polyadd(B,E,-3)
    # identity Ghat = 2 Bhat - 5 epshat
    I=polyadd(polyadd(G,B,-2),E,5)
    if any(c!=0 for c in I): stats['idfail']+=1
    stats['cases']+=1
    while len(M)>1 and M[-1]==0: M.pop()
    if any(c<0 for c in M): stats['neg_coef']+=1
    rts=np.roots(M[::-1]) if len(M)>1 else []
    rr=[r.real for r in rts if abs(r.imag)<1e-9]
    mr=max(rr) if rr else -1e9
    if mr>minroot: minroot=mr; worst=(n,v,M)
    if mr>0: stats['neg_real']+=1
    if len(examples)<6: examples.append((n,v,M,ev(E,0)))
print(stats)
print("largest real root of M (in x = lambda-4):",minroot,"at",worst)
for ex in examples: print("example n=%d v=%d  M(x)=%s  e=%d"%ex)
