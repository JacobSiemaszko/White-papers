# Triply rigid deeply locked colourings: what do their two neighbours on the Phi-chain look like?
import sys
from collections import Counter
from lib import *
def rig(D,c):
    j=special(c); r=[c[(j+t)%5] for t in range(5)]
    a,b,cc,d=r[0],r[1],r[2],r[3]
    f=lambda p,q: sum(1 for K,t in D.clusters(c,p,q) if not t)
    return (f(a,b)+f(cc,d), f(a,cc)+f(b,d), f(a,d)+f(b,cc))   # interior clusters: rho, sigma, tau (relative to this special vertex)
def analyse(m,N,stats,label):
    D=Disc(m,N); cols=colourings(m,N)
    for c in cols:
        if special(c) is None or D.typ(c)!='Cd': continue
        if rig(D,c)!=(0,0,0): continue
        stats['triply rigid deep']+=1
        j=special(c); n0,n1,n2,n3,n4=[(j+t)%5 for t in range(5)]
        a,b,cc,d=c[n0],c[n1],c[n2],c[n3]
        cp=canon(flip(c,comp(D.N,c,n1,b,d),b,d)); cm=canon(flip(c,comp(D.N,c,n4,b,cc),b,cc))
        key=[]
        for y in (cp,cm):
            r=rig(D,y); key.append((D.typ(y),''.join('0' if x==0 else '+' for x in r)))
        stats[tuple(sorted(key))]+=1
if __name__=='__main__':
    stats=Counter()
    for line,(n,rot) in graphs(sys.argv[1:]):
        for v in range(n):
            if len(rot[v])!=5: continue
            m,N,keep=disc(n,rot,v); analyse(m,N,stats,line+' '+chr(97+v))
    print(sys.argv[1:]); 
    for k in sorted(stats,key=str): print('   ',k,stats[k])
