# Potential test: m_int(c) = number of interior Kempe clusters (all 6 colour pairs).
# For each deeply locked colouring: does some single Kempe flip strictly increase m_int ?  (M)
import sys
from collections import Counter
from lib import *
PAIRS=[(0,1),(2,3),(0,2),(1,3),(0,3),(1,2)]
def mint(D,c):
    return sum(1 for p,q in PAIRS for K,t in D.clusters(c,p,q) if not t)
def analyse(m,N,stats,label):
    D=Disc(m,N); cols=colourings(m,N)
    for c in cols:
        if special(c) is None or D.typ(c)!='Cd': continue
        stats['deep']+=1
        m0=mint(D,c); best_ring=-99; best_int=-99; bestphi=-99
        j=special(c); n0,n1,n2,n3,n4=[(j+t)%5 for t in range(5)]
        a,b,cc,d=c[n0],c[n1],c[n2],c[n3]
        for p,q in PAIRS:
            for K,t in D.clusters(c,p,q):
                y=flip(c,K,p,q); dm=mint(D,y)-m0
                if t: best_ring=max(best_ring,dm)
                else: best_int=max(best_int,dm)
        for K,pq in ((comp(D.N,c,n1,b,d),(b,d)),(comp(D.N,c,n4,b,cc),(b,cc))):
            bestphi=max(bestphi,mint(D,flip(c,K,*pq))-m0)
        stats['m0=%d'%min(m0,6)]+=1
        if max(best_ring,best_int)>0: stats['some flip increases']+=1
        else:
            stats['NO INCREASING FLIP']+=1
            if stats['NO INCREASING FLIP']<=3: print('no increasing flip:',label,'m0',m0,'best ring',best_ring,'best interior',best_int)
        if best_ring>0: stats['ring-touching flip increases']+=1
        if bestphi>0: stats['Phi+- increases']+=1
if __name__=='__main__':
    stats=Counter()
    for line,(n,rot) in graphs(sys.argv[1:]):
        for v in range(n):
            if len(rot[v])!=5: continue
            m,N,keep=disc(n,rot,v); analyse(m,N,stats,line+' '+chr(97+v))
    print(sys.argv[1:],dict(sorted(stats.items())))
