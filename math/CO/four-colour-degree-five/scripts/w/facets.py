import numpy as np, itertools
from fractions import Fraction
V=set()
for l in open('vecs.txt'):
    x=tuple(map(int,l.split()))
    if len(x)!=10: continue
    P,B=x[:5],x[5:]
    for r in range(5):
        for refl in (0,1):
            idx=[(r+(-i if refl else i))%5 for i in range(5)]
            Pn=[P[i] for i in idx]; Bn=[B[i] for i in idx]
            V.add((Pn[0]-Bn[2]-Bn[3],)+tuple(Bn))
M=np.array(sorted(V),dtype=np.int64)   # columns: alpha,B0..B4
print(M.shape)
R=range(-3,4)
C=np.array([c for c in itertools.product(R,repeat=6) if any(c) and np.gcd.reduce(c)==1 and c[1:]>=tuple(c[1:][::-1])],dtype=np.int64)
ok=np.ones(len(C),bool)
for i in range(0,len(M),2000): ok&=((C@M[i:i+2000].T)>=0).all(axis=1)
C=C[ok]; vals=C@M.T; print("valid:",len(C))
res=[]
for c,v in zip(C,vals):
    T=M[v==0]
    if len(T)>=5 and np.linalg.matrix_rank(T.astype(float))>=5: res.append((tuple(int(t) for t in c),len(T)))
def canon(c):
    al,B=c[0],c[1:]; best=None
    for r in range(5):
        for refl in (0,1):
            idx=[(r+(-i if refl else i))%5 for i in range(5)]
            t=(al,)+tuple(B[i] for i in idx)
            if best is None or t>best: best=t
    return best
seen={}
for c,k in res: seen.setdefault(canon(c),k)
print("facet candidates (alpha; B0..B4) , #tight points:")
for c,k in sorted(seen.items()): print(c,k)
