# For one map (n, rotation system, v): negative sigma-orbits, their words, the types of the omega-images along them, and the omega-neighbour orbits.
import sys
sys.path.insert(0,'/home/claude/w25')
from arcs import D5, sigma, sigma_inv, omega
from collections import Counter
line=sys.argv[1]+" "+sys.argv[2]; v=int(sys.argv[3])
d=D5(line,v); typ={c:d.typ(c) for c in d.cols}
L={'G0':'0','G1':'1','G2':'2','A':'a','B':'b','C':'c'}
seen=set(); orbs=[]
for c in d.cols:
    if c in seen: continue
    o=[c]; x=sigma(d,c)
    while x!=c: o.append(x); x=sigma(d,x)
    seen|=set(o); orbs.append(o)
orbit_of={c:i for i,o in enumerate(orbs) for c in o}
Q=[(4*sum(typ[y][0]=='G' for y in o)-len(o))/5 for o in orbs]
for i,o in enumerate(orbs):
    if Q[i]>=0: continue
    word=''.join(L[typ[y]] for y in o); om=''.join(L[typ[omega(d,y)]] for y in o)
    fix=''.join('=' if omega(d,y)==y else ('.' if orbit_of[omega(d,y)]!=i else 'i') for y in o)
    print("NEGATIVE orbit len=%d Q=%g"%(len(o),Q[i])); print("  word        ",word); print("  omega-images",om); print("  (= fixed, i same orbit)",fix)
    nb=Counter(orbit_of[omega(d,y)] for y in o if orbit_of[omega(d,y)]!=i)
    print("  omega-neighbour orbits (len, Q, #links):",sorted(((len(orbs[j]),Q[j],m) for j,m in nb.items()),key=lambda z:-z[2]),"  sum Q of neighbours = %g"%sum(Q[j] for j in nb))
