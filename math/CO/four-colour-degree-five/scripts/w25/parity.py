# Parity of pockets.  degT(u) = degree in T (ring vertices have one more neighbour, v).
#  (1) free move or rotation step: the region cut off by the particle's path (the side with one ring vertex) contains an ODD number of vertices of odd degree in T.
#  (2) jump step between P_q and P_{q+1}: the path of the same system that joins the legs q+2 and q+3 cuts off a region around n_{q+3}
#      with an EVEN number of vertices of odd degree.
import sys
from arcs import *
from collections import Counter
tot=Counter()
for ln in sys.stdin:
    ln=ln.strip()
    if not ln: continue
    rot=ln.split()[1].split(',')
    for v in range(len(rot)):
        if len(rot[v])!=5: continue
        d=D5(ln,v); degT=[len(d.N[u])+(1 if u<5 else 0) for u in range(d.m)]
        for c in d.cols:
            kind,j,sing,x=d.info(c); L=d.legs(c)
            for i in sing:
                arc,end=trace(d,c,i,{x,L[i]}); c2=d.move(c,i)[0]; k2=d.info(c2)[0]
                if (end-i)%5 in (1,4):          # single step: pocket = the ring vertex between the two legs
                    rv=i if end==(i-1)%5 else (i+1)%5
                    S=side(d,arc,rv); assert sum(1 for u in range(5) if u in S)==1
                    odd=sum(degT[u]%2 for u in S)
                    name='free' if kind!=k2 else 'rotation'
                    tot[name+(' odd' if odd%2 else ' EVEN')]+=1
                else:                            # jump: displacement 2 or 3
                    assert kind=='P' and k2=='P'
                    # the three x-legs: the short path joins the two x-legs that are not adjacent to... find x-legs q+2,q+3 = the pair of x-legs joined by the other path of this system
                    xl=[k for k in range(5) if L[k]==x]
                    other=[k for k in xl if k!=end]; a,b=other
                    arc2,e2=trace(d,c,a,{x,L[i]}); assert e2==b
                    assert (b-a)%5 in (1,4)
                    rv=a if b==(a-1)%5 else (a+1)%5
                    S=side(d,arc2,rv); assert sum(1 for u in range(5) if u in S)==1
                    odd=sum(degT[u]%2 for u in S)
                    tot['jump'+(' ODD' if odd%2 else ' even')]+=1
print(dict(tot))
