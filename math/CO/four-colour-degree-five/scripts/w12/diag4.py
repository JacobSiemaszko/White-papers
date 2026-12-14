import sys; sys.path.insert(0,'/home/claude/w4')
from lib import *
from hall import slots, variants
from hall3 import gslots
from hall4 import *
import networkx as nx
from collections import Counter
for nn in sys.argv[1:]:
    for line,(n,rot) in graphs(['-m5','-a',nn]):
        for v in range(n):
            if len(rot[v])!=5: continue
            m,N,keep=disc(n,rot,v); D=Disc(m,N); cols=colourings(m,N); T=triangles(n,rot,v,keep)
            deep=[c for c in cols if special(c) is not None and D.typ(c)=='Cd']
            if not deep: continue
            G=nx.DiGraph(); nb={}
            for i,c in enumerate(deep):
                G.add_edge('s',('d',i),capacity=2); S=set()
                for c2 in variants(D,c)+lolli_all(m,N,T,c):
                    if len(set(c2[:5]))<3: continue
                    if special(c2) is None: S|=set(gslots(D,c2))
                    elif D.typ(c2)!='Cd': S|=set(slots(D,N,c2))
                nb[i]=S
                for sl in S: G.add_edge(('d',i),sl,capacity=1); G.add_edge(sl,'t',capacity=1)
            val,(Sside,Tside)=nx.minimum_cut(G,'s','t')
            if val<2*len(deep):
                X=[i for i in range(len(deep)) if ('d',i) in Sside]; NX=set().union(*[nb[i] for i in X])
                cnt=Counter(D.typ(c) for c in cols)
                print(nn,line.split()[1][:20],'v',v,'deep',len(deep),'deficit',2*len(deep)-val,'|X|',len(X),'|N(X)|',len(NX),'sizes',sorted(len(nb[i]) for i in X),
                      'A',cnt['A'],'B',cnt['B1']+cnt['B2'],'slots',2*(cnt['G00c']+cnt['G00i'])+cnt['G01']+cnt['G10'],flush=True)
