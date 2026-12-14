import numpy as np, itertools, sys
from fractions import Fraction
V=set()
for l in open('vecs.txt'):
    x=tuple(map(int,l.split()))
    if len(x)!=10: continue
    P,B=x[:5],x[5:]
    assert len({P[u]-B[(u+2)%5]-B[(u-2)%5] for u in range(5)})==1
    for r in range(5):
        for refl in (0,1):
            idx=[(r+(-i if refl else i))%5 for i in range(5)]
            V.add(tuple(P[i] for i in idx)+tuple(B[i] for i in idx))
print("vectors (sym):",len(V))
pts=[]
for x in V:
    P,B=x[:5],x[5:]; al=P[0]-B[2]-B[3]; tot=sum(x)
    pts.append(tuple(Fraction(c,tot) for c in (al,)+B))
pts=sorted(set(pts)); print("normalised distinct:",len(pts))
A=np.array([[float(c) for c in p] for p in pts])
# affine: sum constraint 5al+3sumB=1 -> drop al, use B coords (5-dim)
from scipy.spatial import ConvexHull
Bc=A[:,1:]
h=ConvexHull(Bc,qhull_options='QJ')
print("hull vertices:",len(h.vertices))
verts=sorted({pts[i] for i in h.vertices})
# cluster facets
eqs=set()
for e in h.equations:
    nrm=e[:5]; off=e[5]
    # facet: nrm.B + off <=0 ; homogenise with 1 = 5al+3sumB
    # nrm.B + off*(5al+3sumB) <= 0
    co=[off*5]+[nrm[i]+3*off for i in range(5)]
    mx=max(abs(c) for c in co); co=tuple(round(-c/mx,3) for c in co)
    eqs.add(co)
print("distinct facet normals (approx):",len(eqs))
import collections
# canonicalise under D5
def canon(c):
    al,B=c[0],c[1:]; best=None
    for r in range(5):
        for refl in (0,1):
            idx=[(r+(-i if refl else i))%5 for i in range(5)]
            t=(al,)+tuple(B[i] for i in idx)
            if best is None or t>best: best=t
    return best
cl=collections.Counter(canon(c) for c in eqs)
for c,k in sorted(cl.items(),key=lambda t:-t[1])[:25]: print(k,c)
print("extreme points (first 30 of",len(verts),"):")
for v in verts[:30]: print([str(c) for c in v])
