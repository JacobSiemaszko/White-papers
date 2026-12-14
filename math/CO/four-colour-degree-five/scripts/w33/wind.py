# Colour winding numbers on a pure rotation cycle.
# Colours live on the 4-cycle (t, w, s, u) (the two diagonals = the pair X that stays fixed along a locked run); every rotation step moves each vertex of the
# swapped side by +1 or -1 along this 4-cycle.  w(x) = net number of turns of the colour of x over the whole (labelled) cycle.
import sys
sys.path.insert(0,'/home/claude/w25')
from arcs import D5, sigma, sigma_inv, omega, arcs, side
from lib import canon
def lmove(d,c,i):
    L=d.legs(c); x=max(set(L),key=L.count); t=x^L[i]
    crossed,leg=d.arc(c,i); S=side(d,crossed,i)   # the pocket: the side of the arc that contains ring vertex n_i (the vertex whose colour changes)
    l=list(c)
    for u in S: l[u]^=t
    return tuple(l),S
def analyse(line,v,base=97,verbose=True):
    d=D5(line,v,base); typ={c:d.typ(c) for c in d.cols}; m=d.m
    seen=set(); out=[]
    for c0 in d.cols:
        if c0 in seen or typ[c0]!='C': continue
        o=[c0]; x=sigma(d,c0)
        while x!=c0: o.append(x); x=sigma(d,x)
        seen|=set(o)
        if any(typ[y]!='C' for y in o): continue
        # labelled run
        kind,j,sing,xx=d.info(c0)
        s,t,u,w=c0[j],c0[(j+1)%5],c0[(j+2)%5],c0[(j+3)%5]
        pos={t:0,w:1,s:2,u:3}
        c=c0; tot=[0]*m; steps=0; sizes=[]; net=[]
        while True:
            kind,j,sing,xx=d.info(c); assert kind=='B'
            c2,S=lmove(d,c,(j+1)%5)
            f=b=0
            for y in S:
                dl=(pos[c2[y]]-pos[c[y]])%4; assert dl in (1,3)
                if dl==1: tot[y]+=1; f+=1
                else: tot[y]-=1; b+=1
            sizes.append(len(S)); net.append(f-b)
            c=c2; steps+=1
            if c==c0: break
            assert steps<2000
        wv=[x//4 for x in tot]; assert all(x%4==0 for x in tot)
        out.append((len(o),steps,wv,sizes,net))
        if verbose:
            print("pure cycle: unlabelled length %d, labelled period %d"%(len(o),steps))
            print("   w on ring:",wv[:5]," w inside:",wv[5:],"  sum w =",sum(wv))
            print("   degrees in D (ring | inside):",[len(d.N[y]) for y in range(5)],[len(d.N[y]) for y in range(5,m)])
            print("   sizes of swapped sides:",sizes); print("   forward minus backward per step:",net," total",sum(net))
            dw=[]
            for y in range(m):
                for z in d.N[y]:
                    if z>y and wv[y]!=wv[z]: dw.append((y,z,wv[y]-wv[z]))
            print("   edges with different w:",len(dw),"of",sum(len(a) for a in d.N)//2)
    return d,out
if __name__=="__main__":
    line=sys.argv[1]+" "+sys.argv[2]; v=int(sys.argv[3]); base=int(sys.argv[4]) if len(sys.argv)>4 else 97
    analyse(line,v,base)
