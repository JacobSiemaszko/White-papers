import itertools, sympy as sp
from fractions import Fraction
ineq=[]
for j in range(5):
    c=[0]*6; c[1+j]=1; ineq.append(("B%d"%j,c))
for u in range(5):
    c=[1]+[0]*5; c[1+(u+2)%5]=1; c[1+(u+3)%5]=1; ineq.append(("P%d"%u,c))
ineq.append(("PENT",[3,1,1,1,1,1]))
rays={}
for S in itertools.combinations(range(11),5):
    Mx=sp.Matrix([ineq[i][1] for i in S])
    ns=Mx.nullspace()
    if len(ns)!=1: continue
    v=ns[0]; v=v*sp.ilcm(*[x.q for x in v]); 
    for sgn in (1,-1):
        w=[int(sgn*x) for x in v]
        if all(sum(a*b for a,b in zip(c,w))>=0 for _,c in ineq):
            g=sp.igcd(*w); w=tuple(x//g for x in w)
            rays[w]=[ineq[i][0] for i in range(11) if sum(a*b for a,b in zip(ineq[i][1],w))==0]
data=set()
for l in open('vecs.txt'):
    x=tuple(map(int,l.split()))
    if len(x)!=10: continue
    P,B=x[:5],x[5:]
    for r in range(5):
        for refl in (0,1):
            idx=[(r+(-i if refl else i))%5 for i in range(5)]
            Pn=[P[i] for i in idx]; Bn=[B[i] for i in idx]
            w=(Pn[0]-Bn[2]-Bn[3],)+tuple(Bn)
            import math
            g=math.gcd(*w) or 1; data.add(tuple(t//g for t in w))
def canon(c):
    al,B=c[0],c[1:]; return max((al,)+tuple(B[(r+(-i if f else i))%5] for i in range(5)) for r in range(5) for f in (0,1))
cls={}
for w,t in rays.items(): cls.setdefault(canon(w),[]).append((w,t))
print("extreme rays:",len(rays),"classes:",len(cls))
for c,lst in sorted(cls.items()):
    w=lst[0][0]; al,B=w[0],w[1:]; P=[al+B[(u+2)%5]+B[(u+3)%5] for u in range(5)]
    print("alpha",al,"B",B,"P",P,"| realised:",sum(1 for w2,_ in lst if w2 in data),"/",len(lst),"| on PENT facet:", "PENT" in lst[0][1])
