import itertools
from collections import defaultdict
def even_subgraphs(edges,nv):
    E=len(edges); res=[]
    for bits in range(1<<E):
        deg=[0]*nv
        for e in range(E):
            if (bits>>e)&1: deg[edges[e][0]]+=1; deg[edges[e][1]]+=1
        if all(d%2==0 for d in deg): res.append(bits)
    return res
def coeff(edges,nv):
    E=len(edges)
    ev=[b for b in even_subgraphs(edges,nv) if b]
    # polys: dict exponent-tuple(base3 int) -> coeff, truncated at exponent<=2
    def mul(p,qm):
        r=defaultdict(int)
        for a,ca in p.items():
            for b in qm:
                # add monomial b (bits) to exponent vector a (tuple)
                ok=True; lst=list(a)
                for e in range(E):
                    if (b>>e)&1:
                        lst[e]+=1
                        if lst[e]>2: ok=False;break
                if ok: r[tuple(lst)]+=ca
        return r
    target=tuple([2]*E)
    p={tuple([0]*E):1}; total=0; k=0
    while p:
        total+=(k+1)*(-1)**k*p.get(target,0)
        p=mul(p,ev); k+=1
    return total
k4=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
prism=[(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(0,3),(1,4),(2,5)]
cube=[(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]
k33=[(i,3+j) for i in range(3) for j in range(3)]
print('K4',coeff(k4,4),'expected',16*6)
print('prism',coeff(prism,6),'expected',-64*6)
print('cube',coeff(cube,8),'expected',256*24)
print('K33 (non-planar)',coeff(k33,6),'(-4)^3*Tait=',-64*12)
