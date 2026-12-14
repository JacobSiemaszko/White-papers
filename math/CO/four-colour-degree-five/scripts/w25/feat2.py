# Potential search with arc features.  Constraint per colouring c (s = sigma, w = omega):
#   [h(sc)-h(c)] + [h(s wc)-h(wc)] <= d(c) + d(wc),   h = theta . F
# Features (two blocks: bad / good colourings): 1, lock bits of the active and the passive particle and their product,
#  lengths of alpha_act, alpha_pas, gamma; common edges of each pair of arcs; sizes of the swept sides of the two particle arcs and of the
#  side of gamma that contains the smaller part of the ring; interior chain counts of the three splits by role; psi of the marked colour.
import sys, pickle
sys.path.insert(0,'/home/claude/w24')
from arcs import *
from feat import inner_count
import numpy as np
NAMES=['1','act','pas','act*pas','len_a','len_p','len_g','i_ap','i_ag','i_pg','S_a','S_p','S_g','Xm','Xo','Ym','Yo','Zm','Zo','psi']
NF=len(NAMES)
def features(d,c,deg):
    kind,j,sing,x=d.info(c); L=d.legs(c)
    if kind=='B':
        act=(j+1)%5; pas=(j+3)%5
        s,t,u,w=c[j],c[(j+1)%5],c[(j+2)%5],c[(j+3)%5]; mu=s
        pairs=[(s,t),(u,w),(s,w),(t,u),(s,u),(t,w)]
    else:
        act=j; pas=(j-1)%5
        a,b,cc=c[j],c[(j+1)%5],c[(j+2)%5]; mu=({0,1,2,3}-{a,b,cc}).pop()
        pairs=[(a,mu),(b,cc),(cc,mu),(a,b),(b,mu),(a,cc)]
    y,z=L[act],L[pas]
    aA,eA=trace(d,c,act,{x,y}); aP,eP=trace(d,c,pas,{x,z}); g,eg=trace(d,c,act,{y,z})
    ca,_=d.move(c,act); cp,_=d.move(c,pas); ka=d.info(ca)[0]; kp=d.info(cp)[0]
    if kind=='B': ba=int(ka=='P'); bp=int(kp=='P'); dd=1 if ba else -1
    else: ba=int(ka=='B'); bp=int(kp=='B'); dd=1 if ba else 3
    # swept side of a particle arc = side that does not contain the other particle's leg (take the ring vertices strictly between start and end going away from the other leg)
    def swept(arc,start,end,other):
        # ring vertex adjacent to the start leg on the side away from `other`
        # legs start=(n_s,n_s+1); choose the endpoint of the start leg that is not separated... use: side containing n_{start+1} if going up (end reached by increasing index without passing other)
        k=start; up=True
        while True:
            k=(k+1)%5
            if k==end: break
            if k==other: up=False; break
        v0=(start+1)%5 if up else start
        return side(d,arc,v0)
    Sa=swept(aA,act,eA,pas); Sp=swept(aP,pas,eP,act)
    # gamma: side containing fewer ring vertices
    S1=side(d,g,(act+1)%5); r1=sum(1 for v in range(5) if v in S1)
    Sg=S1 if r1<=2 else set(range(d.m))-S1
    N=[inner_count(d,c,p,q) for p,q in pairs]
    Vm=[v for v in range(d.m) if c[v]==mu]; psi=2*len(Vm)+d.m-sum(deg[v] for v in Vm)
    sa,sp,sg=set(aA),set(aP),set(g)
    vals=[1,ba,bp,ba*bp,len(aA),len(aP),len(g),len(sa&sp),len(sa&sg),len(sp&sg),len(Sa),len(Sp),len(Sg)]+N+[psi]
    F=np.zeros(2*NF,dtype=np.int64); off=0 if kind=='B' else NF
    F[off:off+NF]=vals
    return F,dd,ca
def rows_of(line,v,rows):
    d=D5(line,v); idx=d.index; n=len(d.cols); deg=[len(d.N[u]) for u in range(d.m)]
    F=[None]*n; dd=[0]*n; sg=[0]*n; om=[0]*n
    for ci,c in enumerate(d.cols):
        F[ci],dd[ci],c2=features(d,c,deg); sg[ci]=idx[c2]; om[ci]=idx[omega(d,c)]
    for ci in range(n):
        cj=om[ci]
        if cj<ci: continue
        r=(F[sg[ci]]-F[ci])+(F[sg[cj]]-F[cj]); rhs=dd[ci]+dd[cj]
        key=tuple(r)
        if key not in rows or rows[key]>rhs: rows[key]=rhs
if __name__=="__main__":
    rows={}; ncase=0
    for ln in sys.stdin:
        ln=ln.strip()
        if not ln: continue
        rot=ln.split()[1].split(',')
        for v in range(len(rot)):
            if len(rot[v])==5: rows_of(ln,v,rows); ncase+=1
    pickle.dump(rows,open(sys.argv[1],'wb'))
    print('cases',ncase,'distinct constraint rows',len(rows))
