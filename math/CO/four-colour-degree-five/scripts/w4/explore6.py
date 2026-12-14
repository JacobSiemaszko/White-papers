# Search for a potential: for each deeply locked colouring c, is there a move m with m(c) not deeply locked, or phi(m(c)) < phi(c)?
import sys
from collections import Counter
from lib import *
PAIRS=[(0,1),(2,3),(0,2),(1,3),(0,3),(1,2)]
def parts(D,c):
    N=D.N; j=special(c); n0,n1,n2,n3,n4=[(j+t)%5 for t in range(5)]
    a,b,cc,d=c[n0],c[n1],c[n2],c[n3]
    K1=comp(N,c,n1,b,d); K4=comp(N,c,n4,b,cc); U0=comp(N,c,n0,a,cc); V0=comp(N,c,n0,a,d); R0=comp(N,c,n0,a,b)
    U2=comp(N,c,n3,b,d); V1=comp(N,c,n1,b,cc); R23=comp(N,c,n2,cc,d)
    return dict(K1=K1,K4=K4,U0=U0,V0=V0,R0=R0,U2=U2,V1=V1,R23=R23,cols=(a,b,cc,d))
POT={
 'K1+K4':lambda p:len(p['K1'])+len(p['K4']),
 'min(K1,K4)':lambda p:min(len(p['K1']),len(p['K4'])),
 'max(K1,K4)':lambda p:max(len(p['K1']),len(p['K4'])),
 'U0+V0':lambda p:len(p['U0'])+len(p['V0'])-1,
 '|U0 n V0|':lambda p:len(p['U0']&p['V0']),
 'R0':lambda p:len(p['R0']),
 '-R0':lambda p:-len(p['R0']),
 'K1uK4':lambda p:len(p['K1']|p['K4']),
 '-(K1+K4)':lambda p:-(len(p['K1'])+len(p['K4'])),
 '-(U0+V0)':lambda p:-(len(p['U0'])+len(p['V0'])),
}
def ringmoves(D,c,p):
    a,b,cc,d=p['cols']; out=[]
    for K,pq in ((p['K1'],(b,d)),(p['K4'],(b,cc)),(p['U0'],(a,cc)),(p['V0'],(a,d)),(p['R0'],(a,b)),(p['U2'],(b,d)),(p['V1'],(b,cc)),(p['R23'],(cc,d))):
        out.append(canon(flip(c,K,*pq)))
    return out
def allmoves(D,c):
    out=[]
    for pq in PAIRS:
        for K,t in D.clusters(c,*pq): out.append(canon(flip(c,K,*pq)))
    return out
def analyse(m,N,stats,label):
    D=Disc(m,N); cols=colourings(m,N)
    for c in cols:
        if special(c) is None or D.typ(c)!='Cd': continue
        stats['deep']+=1
        p=parts(D,c)
        for ms,mv in (('phi',ringmoves(D,c,p)[:2]),('ring8',ringmoves(D,c,p)),('all',allmoves(D,c))):
            esc=any(D.typ(y)!='Cd' for y in mv)
            pp=[parts(D,y) for y in mv if D.typ(y)=='Cd']
            for name,f in POT.items():
                ok=esc or any(f(q)<f(p) for q in pp)
                if not ok: stats['FAIL %s / %s'%(ms,name)]+=1
            if not esc: stats['no direct escape / %s'%ms]+=1
if __name__=='__main__':
    stats=Counter()
    for line,(n,rot) in graphs(sys.argv[1:]):
        for v in range(n):
            if len(rot[v])!=5: continue
            m,N,keep=disc(n,rot,v); analyse(m,N,stats,line+' '+chr(97+v))
    print(sys.argv[1:]); 
    for k in sorted(stats): print('   ',k,stats[k])
