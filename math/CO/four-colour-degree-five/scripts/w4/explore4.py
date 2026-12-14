# Does the Kempe rotation ever map a triply rigid colouring to a triply rigid colouring?  (all bad types with the relevant chain present)
import sys
from collections import Counter
from lib import *
def rig(D,c):
    j=special(c); r=[c[(j+t)%5] for t in range(5)]
    a,b,cc,d=r[0],r[1],r[2],r[3]
    f=lambda p,q: sum(1 for K,t in D.clusters(c,p,q) if not t)
    return (f(a,b)+f(cc,d), f(a,cc)+f(b,d), f(a,d)+f(b,cc))
def analyse(m,N,stats,label):
    D=Disc(m,N); cols=colourings(m,N)
    for c in cols:
        if special(c) is None: continue
        t=D.typ(c)
        if rig(D,c)!=(0,0,0): continue
        stats['triply rigid bad '+t]+=1
        j=special(c); n0,n1,n2,n3,n4=[(j+u)%5 for u in range(5)]
        a,b,cc,d=c[n0],c[n1],c[n2],c[n3]
        if t in ('B1','Ck','Ci','Cs','Cd'):          # x1=1: Phi+ defined
            y=canon(flip(c,comp(D.N,c,n1,b,d),b,d)); r=rig(D,y)
            stats['Phi+ of rigid %s -> rigidity %s'%(t,''.join('0' if x==0 else '+' for x in r))]+=1
            if r==(0,0,0):
                stats['RIGID->RIGID']+=1
                if stats['RIGID->RIGID']<=3: print('rigid->rigid example:',label,t,D.typ(y),c)
if __name__=='__main__':
    stats=Counter()
    for line,(n,rot) in graphs(sys.argv[1:]):
        for v in range(n):
            if len(rot[v])!=5: continue
            m,N,keep=disc(n,rot,v); analyse(m,N,stats,line+' '+chr(97+v))
    print(sys.argv[1:]); 
    for k in sorted(stats,key=str): print('   ',k,stats[k])
