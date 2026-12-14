import sys, numpy as np
from fractions import Fraction
from math import gcd
from scipy.spatial import ConvexHull
rows=set()
for f in sys.argv[1:]:
    for line in open(f):
        t=tuple(int(x) for x in line.split())
        if sum(t)>0: rows.add(t)
rows=sorted(rows)
print('distinct vectors',len(rows))
V=np.array(rows,dtype=float); N=V.sum(axis=1,keepdims=True)
P=np.unique(np.round((V/N)[:, [0,1,2,5]],12),axis=0)   # A,B,C,G2 normalised
print('distinct normalised points',len(P))
hull=ConvexHull(P,qhull_options='QJ')
print('hull vertices',len(hull.vertices),'facets (simplices)',len(hull.equations))
# merge coplanar simplices -> unique facet normals
eqs={}
for e in hull.equations:
    key=tuple(np.round(e/np.abs(e).max(),6))
    eqs[key]=e
print('distinct facet hyperplanes',len(eqs))
names=['A','B','C','G0','G1','G2']
def to6(e):
    # e: a.(A,B,C,G2)/N + b <= 0   ->  inequality  -(a.(A,B,C,G2) + b*N) >= 0, N = sum of all six
    a=e[:4]; b=e[4]
    c=np.zeros(6); c[0]=-a[0]-b; c[1]=-a[1]-b; c[2]=-a[2]-b; c[3]=-b; c[4]=-b; c[5]=-a[3]-b
    # eliminate using relation r = -2A - B + 2G0 + G1 = 0: remove G1 coefficient: c -= c[4]*r
    r=np.array([-2,-1,0,2,1,0.0]); c=c-c[4]*r
    return c
out=[]
for key,e in eqs.items():
    c=to6(e); m=np.abs(c).max(); c=c/m
    # rationalise
    fr=[Fraction(float(x)).limit_denominator(60) for x in c]
    L=1
    for x in fr: L=L*x.denominator//gcd(L,x.denominator)
    ints=[int(x*L) for x in fr]
    g=0
    for x in ints: g=gcd(g,abs(x))
    if g: ints=[x//g for x in ints]
    vals=V@np.array(ints,dtype=float)
    out.append((int((np.abs(vals)<1e-9).sum()),vals.min(),ints))
seen=set()
for t,mn,ints in sorted(out,key=lambda z:-z[0]):
    if tuple(ints) in seen: continue
    seen.add(tuple(ints))
    s=' '.join('%+d*%s'%(c,nm) for c,nm in zip(ints,names) if c)
    print('%-50s >= 0   tight on %d vectors, min value %.1f'%(s,t,mn))
