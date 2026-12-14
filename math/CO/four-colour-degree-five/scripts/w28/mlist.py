import sys, subprocess, sympy as sp
x=sp.symbols('x')
def polymul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,p in enumerate(a):
        for j,q in enumerate(b): r[i+j]+=p*q
    return r
def polyadd(a,b,s=1):
    r=[0]*max(len(a),len(b))
    for i,p in enumerate(a): r[i]+=p
    for i,q in enumerate(b): r[i]+=s*q
    return r
def fall(shift,j):
    r=[1]
    for t in range(j): r=polymul(r,[shift-t,1])
    return r
n=int(sys.argv[1]); opt=sys.argv[2] if len(sys.argv)>2 else "-a"
tri=subprocess.run(f"/home/claude/bin_plantri {opt} {n} 2>/dev/null",shell=True,capture_output=True,text=True).stdout.splitlines()
out=subprocess.run(f"/home/claude/bin_plantri {opt} {n} 2>/dev/null | ./mpoly",shell=True,capture_output=True,text=True).stdout.splitlines()
from collections import Counter
C=Counter()
for line in out:
    h,t=line.split('|'); nn,v=map(int,h.split()); a=list(map(int,t.split()))
    B=[0];E=[0]
    for i in range(len(a)//3):
        k=3+i; e,b,g=a[3*i:3*i+3]
        if k>=4 and b: B=polyadd(B,[b*c for c in fall(0,k-4)])
        if k>=5 and e: E=polyadd(E,[e*c for c in fall(-1,k-5)])
    M=polyadd(B,E,-3); Mp=sum(c*x**i for i,c in enumerate(M)); Ep=sum(c*x**i for i,c in enumerate(E))
    C[(str(sp.factor(Mp)),str(sp.factor(Ep)))]+=1
for (m,e),c in sorted(C.items(),key=lambda z:-z[1]): print("%5d x  M = %-45s epshat = %s"%(c,m,e))
