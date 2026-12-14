# Escape depth of deeply locked colourings in the "ring-touching Kempe graph":
# moves = Phi+ (flip K1), Phi- (flip K4), and the six canonical all-interior-cluster flips (= flips of ring clusters up to renaming).
import sys
from collections import Counter, deque
from lib import *
def moves(D,c):
    N=D.N; j=special(c); n0,n1,n2,n3,n4=[(j+t)%5 for t in range(5)]
    a,b,cc,d=c[n0],c[n1],c[n2],c[n3]
    out=[]
    for pq in ((a,b),(cc,d),(a,cc),(b,d),(a,d),(b,cc)):
        y=D.iota(c,*pq)
        if y!=c: out.append(y)
    K1=comp(N,c,n1,b,d); out.append(canon(flip(c,K1,b,d)))
    K4=comp(N,c,n4,b,cc); out.append(canon(flip(c,K4,b,cc)))
    return out
def analyse(m,N,stats,label):
    D=Disc(m,N); cols=colourings(m,N)
    bad=[c for c in cols if special(c) is not None]
    deep=set(c for c in bad if D.typ(c)=='Cd')
    if not deep: return
    dist={}; frontier=[]
    for c in deep:
        if any(D.typ(y)!='Cd' for y in moves(D,c)): dist[c]=1; frontier.append(c)
    # BFS inward: need reverse moves; moves are involutive/bijective so graph is symmetric
    dq=deque(frontier)
    while dq:
        x=dq.popleft()
        for y in moves(D,x):
            if y in deep and y not in dist: dist[y]=dist[x]+1; dq.append(y)
    for c in deep:
        dd=dist.get(c,99); stats['depth_%d'%dd]+=1
        if dd>=stats.get('maxdepth',0):
            if dd>stats.get('maxdepth',0): stats['maxdepth']=dd; print('  new max escape depth',dd,label,flush=True)
if __name__=='__main__':
    stats=Counter()
    src=sys.argv[1:]
    for line,(n,rot) in graphs(src):
        for v in range(n):
            if len(rot[v])!=5: continue
            m,N,keep=disc(n,rot,v); analyse(m,N,stats,line+' '+chr(97+v))
    print(src,{k:stats[k] for k in sorted(stats)})
