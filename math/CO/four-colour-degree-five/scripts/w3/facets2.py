import sys
from fractions import Fraction
from math import gcd
import cdd
rows=set()
for f in sys.argv[1:]:
    for line in open(f):
        rows.add(tuple(int(x) for x in line.split()))
rows=sorted(rows)
print('distinct vectors',len(rows))
names=['A','B','C','G0','G1','G2']
mat=cdd.matrix_from_array([[0]+list(v) for v in rows], rep_type=cdd.RepType.GENERATOR)
poly=cdd.polyhedron_from_matrix(mat)
H=cdd.copy_inequalities(poly)
lin=set(H.lin_set)
def norm(co):
    fr=[Fraction(x).limit_denominator(10**9) for x in co]
    L=1
    for x in fr: L=L*x.denominator//gcd(L,x.denominator)
    ints=[int(x*L) for x in fr]
    g=0
    for x in ints: g=gcd(g,abs(x))
    return [x//g for x in ints] if g else ints
for i,r in enumerate(H.array):
    ints=norm(r[1:])
    s=' '.join('%+d*%s'%(c,nm) for c,nm in zip(ints,names) if c)
    # count tight vectors
    t=sum(1 for v in rows if sum(a*b for a,b in zip(ints,v))==0)
    print('EQ  ' if i in lin else 'INEQ', s, '= 0' if i in lin else '>= 0', '  [tight on %d vectors]'%t)
G=cdd.copy_generators(poly)
print('extreme rays:',len(G.array))
for r in G.array:
    print('  ',norm(r[1:]))
