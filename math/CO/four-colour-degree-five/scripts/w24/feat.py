# Search for a potential h(c) = theta . F(c) with   d(c) + d(wc) >= [h(sc)-h(c)] + [h(s wc)-h(wc)]   for all colourings c
# (s = sigma, forward particle move;  w = omega;  d = forward displacement).  Summed over an orbit of <sigma, omega> this gives sum d >= 0.
# Features F(c) (separately for bad and good colourings): 1, interior chain counts by role (Xm,Xo,Ym,Yo,Zm,Zo), psi of the marked colour, type bits.
import sys, pickle
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4'); sys.path.insert(0,'/home/claude/w23'); sys.path.insert(0,'/home/claude/w24')
from orbits import D5
from dessin import omega
from collections import Counter
import numpy as np
NF=11
def inner_count(d,c,p,q):
    seen=set(); k=0
    for s0 in range(d.m):
        if s0 in seen or c[s0] not in (p,q): continue
        K={s0}; st=[s0]
        while st:
            x=st.pop()
            for y in d.N[x]:
                if y not in K and c[y] in (p,q): K.add(y); st.append(y)
        seen|=K
        if min(K)>4: k+=1
    return k
def features(d,c,deg):
    kind,j,sing,x=d.info(c)
    if kind=='B':
        s,t,u,w=c[j],c[(j+1)%5],c[(j+2)%5],c[(j+3)%5]; mu=s; act=(j+1)%5; pas=(j+3)%5
        pairs=[(s,t),(u,w),(s,w),(t,u),(s,u),(t,w)]
    else:
        a,b,cc=c[j],c[(j+1)%5],c[(j+2)%5]; mu=({0,1,2,3}-{a,b,cc}).pop(); act=j; pas=(j-1)%5
        pairs=[(a,mu),(b,cc),(cc,mu),(a,b),(b,mu),(a,cc)]
    N=[inner_count(d,c,p,q) for p,q in pairs]
    Vm=[v for v in range(d.m) if c[v]==mu]; psi=2*len(Vm)+d.m-sum(deg[v] for v in Vm)
    ca,la=d.move(c,act); cp,lp=d.move(c,pas); ka=d.info(ca)[0]; kp=d.info(cp)[0]
    if kind=='B': ba=int(ka=='P'); bp=int(kp=='P'); dd=1 if ba else -1
    else: ba=int(ka=='B'); bp=int(kp=='B'); dd=1 if ba else 3
    F=np.zeros(2*NF,dtype=np.int64); off=0 if kind=='B' else NF
    F[off:off+NF]=[1]+N+[psi,ba,bp,ba*bp]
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
