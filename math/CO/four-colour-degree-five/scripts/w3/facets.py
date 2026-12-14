import pickle, sys, itertools
from fractions import Fraction
import cdd
rows=set()
for f in sys.argv[1:]:
    rows|=set(pickle.load(open(f,'rb')))
rows=sorted(rows)
print('vectors',len(rows))
BK=[(1,1,0,0),(1,0,0,0),(0,1,0,0),(1,0,0,1),(0,1,1,0),(0,0,0,0),(0,0,1,0),(0,0,0,1),(0,0,1,1)]
GK=[(1,1,0,0),(1,0,0,0),(0,1,0,0),(1,0,1,0),(0,1,0,1),(0,0,0,0),(0,0,1,0),(0,0,0,1),(0,0,1,1)]
names=['C','Bx1','Bx2','Bx1y2','Bx2y1','A00','Ay1','Ay2','Ay12','G2','Gp1','Gp2','Gp1r1','Gp2r2','G0_00','G0_r1','G0_r2','G0_r12']
# mirror-symmetrise: sum mirror pairs
def sym(v):
    d=dict(zip(names,v))
    return (d['C'], d['Bx1']+d['Bx2'], d['Bx1y2']+d['Bx2y1'], d['A00'], d['Ay1']+d['Ay2'], d['Ay12'],
            d['G2'], d['Gp1']+d['Gp2'], d['Gp1r1']+d['Gp2r2'], d['G0_00'], d['G0_r1']+d['G0_r2'], d['G0_r12'])
snames=['C','B0','B1','A0','A1','A2','G2','G1_0','G1_1','G0_0','G0_1','G0_2']
S=sorted(set(sym(v) for v in rows))
print('symmetrised distinct',len(S))
mat=cdd.matrix_from_array([[0]+list(v) for v in S], rep_type=cdd.RepType.GENERATOR)
poly=cdd.polyhedron_from_matrix(mat)
H=cdd.copy_inequalities(poly)
lin=set(H.lin_set)
for i,r in enumerate(H.array):
    co=r[1:]
    # normalise
    fr=[Fraction(x).limit_denominator(10**6) for x in co]
    from math import lcm, gcd
    L=1
    for x in fr: L=lcm(L,x.denominator)
    ints=[int(x*L) for x in fr]
    g=0
    for x in ints: g=gcd(g,abs(x))
    ints=[x//g for x in ints] if g else ints
    s=' '.join('%+d*%s'%(c,nm) for c,nm in zip(ints,snames) if c)
    print('EQ ' if i in lin else 'INEQ', s, '= 0' if i in lin else '>= 0')
