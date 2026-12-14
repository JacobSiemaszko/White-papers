# Consistency of the two computations for d = 5:
#   (lambda-2)^2 P(T) - (lambda-3)^3 P(T-v)  ==  lambda(lambda-1)(lambda-2) (lambda-3) (lambda^2-3lambda+1) * M ,   M = Bhat - 3 epshat
# and the Kempe count at lambda = 5, 6 :  (lambda-4) B_lab - 3 E_lab >= 0.
import subprocess, sys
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
def fallx(shift,j):
    r=[1]
    for t in range(j): r=polymul(r,[shift-t,1])
    return r
def trim(p):
    p=p[:]
    while len(p)>1 and p[-1]==0: p.pop()
    return p
def ev(p,x): return sum(c*x**i for i,c in enumerate(p))
n=int(sys.argv[1])
A=subprocess.run(f"/home/claude/bin_plantri -a {n} 2>/dev/null | ./mpoly",shell=True,capture_output=True,text=True).stdout.splitlines()
Bq=subprocess.run(f"/home/claude/bin_plantri -a {n} 2>/dev/null | ./qlaw 5 5",shell=True,capture_output=True,text=True).stdout.splitlines()
assert len(A)==len(Bq); bad=0; kempe_fail=0
for la,lb in zip(A,Bq):
    h,t=la.split('|'); a=list(map(int,t.split())); B=[0];E=[0]
    for i in range(len(a)//3):
        k=3+i; e,b,g=a[3*i:3*i+3]
        if k>=4 and b: B=polyadd(B,[b*c for c in fallx(0,k-4)])
        if k>=5 and e: E=polyadd(E,[e*c for c in fallx(-1,k-5)])
    M=polyadd(B,E,-3)
    h2,t2=lb.split('|'); assert h.split()[:2]==h2.split()[:2]; q=list(map(int,t2.split())); PD=[0];PT=[0]
    for i in range(0,len(q),3):
        k,r,c=q[i:i+3]; f=[c*z for z in fallx(4,k)]
        PD=polyadd(PD,f); PT=polyadd(PT,polymul(f,[4-r,1]))
    L=polyadd(polymul([4,4,1],PT),polymul([1,3,3,1],PD),-1)
    rhs=M
    for f in ([4,1],[3,1],[2,1],[1,1],[5,5,1]): rhs=polymul(rhs,f)
    if trim(L)!=trim(rhs): bad+=1
    for x in (1,2):   # lambda = 5, 6 : (lambda)_5 * M = (lambda-4) B_lab - 3 E_lab
        if ev(M,x)<0: kempe_fail+=1
print("n=%d cases %d  formula mismatches %d  M<0 at lambda=5,6: %d"%(n,len(A),bad,kempe_fail))
