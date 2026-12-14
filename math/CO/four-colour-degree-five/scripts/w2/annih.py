# Check my derived criterion: the system is unsolvable  <=>  some annihilator flow h has an ODD number of
# "type-B" vertices (all three h-values nonzero, yet each vanishes on the flow plane at that vertex).
import random, itertools
from cdcsys import *
random.seed(4)
def kernel(rows,nv):
    # rows: list of int bitmasks (equations = 0); return basis of solution space
    piv={}
    for r in rows:
        while r:
            hb=r.bit_length()-1
            if hb in piv: r^=piv[hb]
            else: piv[hb]=r; break
    # back-substitute: free vars
    pv=sorted(piv); free=[i for i in range(nv) if i not in piv]
    # reduce
    for hb in sorted(piv):
        for hb2 in piv:
            if hb2!=hb and piv[hb2]>>hb&1: piv[hb2]^=piv[hb]
    basis=[]
    for fr in free:
        x=1<<fr
        for hb,r in piv.items():
            if r>>fr&1: x|=1<<hb
        basis.append(x)
    return basis
def dot(a,b): return bin(a&b).count("1")&1
def check(name,n,E,k,trials):
    inc=[[] for _ in range(n)]
    for i,(u,v) in enumerate(E): inc[u].append(i); inc[v].append(i)
    B=cycle_basis(n,E); agree=tot=0; dims=[]
    for _ in range(trials):
        f=rand_flow(n,E,k,B)
        if f is None: continue
        rows=[]
        for i in range(len(E)):            # h_e . f(e) = 0
            r=0
            for bit in range(k):
                if f[i]>>bit&1: r|=1<<(i*k+bit)
            rows.append(r)
        for v in range(n):                 # sum of h at v = 0
            for bit in range(k):
                r=0
                for i in inc[v]: r|=1<<(i*k+bit)
                rows.append(r)
        ker=kernel(rows,len(E)*k); dims.append(len(ker))
        if len(ker)>18: continue
        odd=False
        for mask in range(1<<len(ker)):
            x=0
            for j in range(len(ker)):
                if mask>>j&1: x^=ker[j]
            h=[(x>>(i*k))&((1<<k)-1) for i in range(len(E))]
            Bc=0
            for v in range(n):
                a,b,c=inc[v]
                if h[a] and h[b] and h[c] and dot(h[b],f[a])==0: Bc+=1
            if Bc&1: odd=True;break
        tot+=1; agree+= (odd==(not solvable(n,E,k,f)))
    print("%-34s k=%d flows=%d criterion agrees=%d annihilator dims %d..%d"%(name,k,tot,agree,min(dims),max(dims)))
check("prism6 (planar)",*prism(6),4,40)
check("K33",*k33(),4,60)
check("Petersen",*petersen(),4,60)
check("Petersen",*petersen(),3,40)
check("Mobius ladder 8",*mobius(4),4,40)
