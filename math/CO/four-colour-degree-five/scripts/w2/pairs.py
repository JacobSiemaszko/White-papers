# Reduced form (derived): an obstruction to planarity is a pair of Z_2^2-valued flows (h,g) on a cubic graph,
# zeros allowed, with <h_e,g_e>=0 on every edge, such that the number of vertices where h is locally
# nowhere-zero and g vanishes on all three edges ("type B") is odd.
import itertools, sys, random
from collections import Counter
from cdcsys import *
def flows2(n,E):
    B=cycle_basis(n,E); m=len(E); vecs=[]
    for mask in range(1<<len(B)):
        s=0
        for j,c in enumerate(B):
            if mask>>j&1:
                for i in c: s^=1<<i
        vecs.append(s)
    return vecs          # each: bitmask of an even subgraph
def analyse(name,n,E,limit=None):
    inc=[[] for _ in range(n)]
    for i,(u,v) in enumerate(E): inc[u].append(i); inc[v].append(i)
    ev=flows2(n,E); m=len(E); full=(1<<m)-1
    vmask=[sum(1<<i for i in inc[v]) for v in range(n)]
    odd=0; tot=0; best=None; stats=Counter()
    pairs=itertools.product(ev,repeat=2)
    hs=list(itertools.product(ev,repeat=2))
    if limit and len(hs)>limit: random.seed(1); hs=random.sample(hs,limit)
    for H1,H2 in hs:
        # locally nowhere-zero vertices of h: H1 and H2 both have degree 2 at v and share exactly one edge
        nz=[v for v in range(n) if bin(H1&vmask[v]).count("1")==2 and bin(H2&vmask[v]).count("1")==2 and bin(H1&H2&vmask[v]).count("1")==1]
        if not nz: continue
        zeros=full&~(H1|H2)
        # g=(G1,G2): orthogonality: e in H1&G1  iff  e in H2&G2   <=> (H1&G1)==(H2&G2)
        found=False
        for G1 in ev:
            a=H1&G1
            for G2 in ev:
                if a!=(H2&G2): continue
                G=G1|G2
                Bc=sum(1 for v in nz if not (G&vmask[v]))
                tot+=1
                if Bc&1:
                    odd+=1; found=True
                    key=(bin(zeros).count("1"),bin(full&~G).count("1"))
                    stats[key]+=1
                    if best is None or key<best[0]: best=(key,H1,H2,G1,G2,Bc)
    print("%-28s admissible pairs=%d odd pairs=%d"%(name,tot,odd))
    if best:
        key,H1,H2,G1,G2,Bc=best
        print("   simplest odd pair: h has %d zero edges, g has %d zero edges, B=%d"%(key[0],key[1],Bc))
        print("   zero-count profile (h zeros, g zeros): count ->",sorted(stats.items())[:6])
    return best
analyse("prism3 (planar)",*prism(3))
analyse("cube (planar)",*prism(4))
analyse("K33",*k33())
analyse("Petersen",*petersen())
