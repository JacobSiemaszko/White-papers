# Three particle arcs of a colouring of D = T - v (dual picture): alpha_P, alpha_Q (two-coloured arcs from the particle legs in the systems {x, value of the leg})
# and gamma (the arc of the system {y,z} joining the two particle legs).  Shared edges: alpha_P & alpha_Q share x-edges, alpha_P & gamma share edges of P's value, etc.
import sys
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4'); sys.path.insert(0,'/home/claude/w23'); sys.path.insert(0,'/home/claude/w24')
from orbits import D5
from lib import canon
from dessin import omega
def trace(d,c,leg,pair):
    """two-coloured dual arc starting at ring edge `leg` (n_leg n_leg+1) in the system `pair` (set of two edge values); returns (crossed edges, end leg)"""
    a,b=sorted((leg,(leg+1)%5)); cur=(a,b); assert (c[a]^c[b]) in pair
    crossed=[cur]; f=d.ef[cur][0]
    while True:
        F=d.faces[f]; e=None
        for p,q in ((F[0],F[1]),(F[0],F[2]),(F[1],F[2])):
            if (p,q)!=cur and (c[p]^c[q]) in pair: e=(p,q)
        crossed.append(e); fl=d.ef[e]
        if len(fl)==1:
            p,q=e; return crossed,(p if (q-p)==1 else q)
        f=fl[0] if fl[1]==f else fl[1]; cur=e
def side(d,crossed,start):
    cr=set(crossed); S={start}; st=[start]
    while st:
        u=st.pop()
        for w in d.N[u]:
            if w not in S and (min(u,w),max(u,w)) not in cr: S.add(w); st.append(w)
    return S
def arcs(d,c):
    """returns dict with particle legs (lo, hi in the order used by sigma), values and the three arcs"""
    kind,j,sing,x=d.info(c); L=d.legs(c)
    if kind=='B': P,Q=(j+1)%5,(j+3)%5        # sigma moves the particle at j+1
    else:         P,Q=j,(j-1)%5              # good: particles at legs j-1, j (flank n_j); sigma moves the particle at leg j
    y,z=L[P],L[Q]
    aP,eP=trace(d,c,P,{x,y}); aQ,eQ=trace(d,c,Q,{x,z}); g,eg=trace(d,c,P,{y,z}); assert eg==Q
    return dict(kind=kind,j=j,P=P,Q=Q,x=x,y=y,z=z,aP=aP,eP=eP,aQ=aQ,eQ=eQ,g=g)
def sigma(d,c):
    kind,j,sing,x=d.info(c); act=(j+1)%5 if kind=='B' else j
    return d.move(c,act)[0]
def sigma_inv(d,c):
    kind,j,sing,x=d.info(c); act=(j+3)%5 if kind=='B' else (j-1)%5
    return d.move(c,act)[0]
if __name__=="__main__":
    # check: sigma and sigma_inv are inverse; arcs consistent with the moves
    line="17 bcdef,afghic,abijd,acjke,adklf,aelmgb,bfmnh,bgnoi,bhopjc,cipkd,djple,ekpqmf,flqng,gmqoh,hnqpi,ioqlkj,lponm"; v=3
    d=D5(line,v)
    for c in d.cols:
        assert sigma_inv(d,sigma(d,c))==c and sigma(d,sigma_inv(d,c))==c
        A=arcs(d,c)
    print("ok",len(d.cols))
