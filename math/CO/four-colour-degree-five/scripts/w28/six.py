# Degree 6: check  L_6 = q(q-1)(q^2-3q+1) * { [(q-2)^3 + (q-3)^2 (q-1)] * A + (q-2)^2 (q-3)^2 * M },
#   A = N_2/(q)_2 ,  M = N_5/(q)_5 - 6 N_6/(q)_6   (N_r = number of q-colourings of T - v with exactly r colours on the ring),
# and M >= 0 at q = 6, 7, 8 (Kempe), while M(4) can be negative.
import sys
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
def fall(shift,j):      # (q+shift)_j in the variable x = q-4 :  (x+4+shift)(x+3+shift)...
    r=[1]
    for t in range(j): r=polymul(r,[4+shift-t,1])
    return r
def trim(p):
    p=p[:]
    while len(p)>1 and p[-1]==0: p.pop()
    return p
def ev(p,x): return sum(c*x**i for i,c in enumerate(p))
cases=0; bad=0; negK=0; neg4=0
for line in sys.stdin:
    h,t=line.split('|'); n,v,d=map(int,h.split())
    if d!=6: continue
    a=list(map(int,t.split())); PD=[0];PT=[0];A=[0];B5=[0];E6=[0]
    for i in range(0,len(a),3):
        k,r,c=a[i:i+3]; f=[c*z for z in fall(0,k)]
        PD=polyadd(PD,f); PT=polyadd(PT,polymul(f,[4-r,1]))
        if r==2: A=polyadd(A,[c*z for z in fall(-2,k-2)])
        if r==5: B5=polyadd(B5,[c*z for z in fall(-5,k-5)])
        if r==6: E6=polyadd(E6,[c*z for z in fall(-6,k-6)])
    M=polyadd(B5,[6*z for z in E6],-1)
    L=polyadd(polymul([8,12,6,1],PT),polymul([1,4,6,4,1],PD),-1)          # (x+2)^3 P(T) - (x+1)^4 P(D)
    c1=polyadd([8,12,6,1],polymul([1,2,1],[3,1]))                          # (x+2)^3 + (x+1)^2 (x+3)
    c2=polymul([4,4,1],[1,2,1])                                            # (x+2)^2 (x+1)^2
    R=polyadd(polymul(c1,A),polymul(c2,M))
    for f in ([4,1],[3,1],[5,5,1]): R=polymul(R,f)
    cases+=1
    if trim(L)!=trim(R): bad+=1
    if any(ev(M,x)<0 for x in (2,3,4)): negK+=1
    if ev(M,0)<0: neg4+=1
print("degree 6: cases %d, formula mismatches %d, M<0 at q=6,7,8: %d, M<0 at q=4: %d"%(cases,bad,negK,neg4))
