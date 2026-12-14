import sys, numpy as np
from fractions import Fraction
from math import gcd
from scipy.spatial import ConvexHull
import cdd
rows=set()
for f in sys.argv[1:]:
    with open(f) as fh:
        for line in fh:
            t=tuple(int(x) for x in line.split())
            if sum(t)>0: rows.add(t)
rows=np.array(sorted(rows),dtype=np.int64)
print('distinct vectors',len(rows))
V=rows.astype(float); N=V.sum(axis=1,keepdims=True)
P=(V/N)[:, [0,1,2,5]]
hull=ConvexHull(P,qhull_options='QJ Pp')
vid=sorted(set(hull.vertices.tolist()))
print('approx hull vertices',len(vid))
# exact facets from candidate vertices with cdd (rational)
gens=[[0]+[int(x) for x in rows[i]] for i in vid]
mat=cdd.matrix_from_array(gens, rep_type=cdd.RepType.GENERATOR)
poly=cdd.polyhedron_from_matrix(mat)
H=cdd.copy_inequalities(poly); lin=set(H.lin_set)
names=['A','B','C','G0','G1','G2']
def norm(co):
    fr=[Fraction(x).limit_denominator(10**9) for x in co]
    L=1
    for x in fr: L=L*x.denominator//gcd(L,x.denominator)
    ints=[int(x*L) for x in fr]
    g=0
    for x in ints: g=gcd(g,abs(x))
    return [x//g for x in ints] if g else ints
res=[]
for i,r in enumerate(H.array):
    ints=norm(r[1:])
    vals=rows@np.array(ints,dtype=np.int64)
    res.append((i in lin,int((vals==0).sum()),int(vals.min()),ints))
for islin,t,mn,ints in sorted(res,key=lambda z:(-z[0],-z[1])):
    s=' '.join('%+d*%s'%(c,nm) for c,nm in zip(ints,names) if c)
    print('%s %-46s %s  tight on %d vectors; min over all data %d'%('EQ  ' if islin else 'INEQ',s,'= 0' if islin else '>= 0',t,mn))
