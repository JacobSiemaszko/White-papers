import sys; sys.path.insert(0,'/home/claude/w4')
from lib import *
from hall import slots, variants
from collections import Counter
import networkx as nx
def owner(D,N,g,pair):
    r=g[:5]; u=[t for t in range(5) if r[(t+1)%5]==r[(t+3)%5] and r[(t+2)%5]==r[(t+4)%5]][0]
    other=frozenset(((u+1)%5,(u+3)%5)) if pair==frozenset(((u+2)%5,(u+4)%5)) else frozenset(((u+2)%5,(u+4)%5))
    j=[t for t in pair if frozenset(((t+1)%5,(t-1)%5))==other][0]; y=[t for t in pair if t!=j][0]
    delta=6-len(set(r)) and [c for c in range(4) if c not in r][0]
    return canon(flip(g,comp(N,g,y,g[y],delta),g[y],delta))
def rigid(D,c):
    j=special(c); r=[c[(j+t)%5] for t in range(5)]; a,b,cc,d=r[0],r[1],r[2],r[3]
    f=lambda p,q: sum(1 for K,t in D.clusters(c,p,q) if not t)
    return (f(a,b)+f(cc,d)==0, f(a,cc)+f(b,d)==0, f(a,d)+f(b,cc)==0)
S=Counter()
for nn in sys.argv[1:]:
    for line,(n,rot) in graphs(['-m5','-a',nn]):
        for v in range(n):
            if len(rot[v])!=5: continue
            m,N,keep=disc(n,rot,v); D=Disc(m,N); cols=colourings(m,N)
            deep=[c for c in cols if special(c) is not None and D.typ(c)=='Cd']
            if not deep: continue
            allslots=set()
            for c in cols:
                if special(c) is not None and D.typ(c) in('A','B1','B2'): allslots|=set(slots(D,N,c))
            reach=set(); G=nx.DiGraph()
            for i,c in enumerate(deep):
                G.add_edge('s',('d',i),capacity=2); Sx=set()
                for c2 in variants(D,c):
                    if D.typ(c2)!='Cd': Sx|=set(slots(D,N,c2))
                reach|=Sx
                for sl in Sx: G.add_edge(('d',i),sl,capacity=1); G.add_edge(sl,'t',capacity=1)
                rg=rigid(D,c); S[('deep_reach0' if not Sx else 'deep_reach+', sum(rg))]+=1
            for sl in allslots:
                o=owner(D,N,*sl); t=D.typ(o)[0]; go=D.typ(sl[0])
                S[('slot','reached' if sl in reach else 'unreached','owner '+t, go)]+=1
            S['slots_total']+=len(allslots); S['slots_reached']+=len(reach&allslots); S['tokens']+=2*len(deep); S['stray']+=len(reach-allslots)
    print(nn); [print('  ',k,v) for k,v in sorted(S.items(),key=str)]
