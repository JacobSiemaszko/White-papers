# Matching radius.  Fibre j = bad colourings with special vertex n_j (B_j) and good colourings with n_j unique (P_j).
# Left nodes: locked colourings C_j.  Right nodes ("payers"): colourings of B_j with two free moves (A_j), all of P_j,
# and the jump steps over the fibre (between P_{j+1},P_{j+2} and between P_{j+3},P_{j+4}).
# Edge c -- r if r (or an endpoint of the jump step r) is within distance k of c in the graph with moves sigma, sigma^-1, omega.
# For each case and each j: the smallest k for which a matching saturating C_j exists.
import sys
sys.path.insert(0,'/home/claude/w25'); sys.path.insert(0,'/home/claude/w24')
from arcs import *
from collections import Counter, deque
import networkx as nx
from networkx.algorithms import bipartite
KMAX=int(sys.argv[1]) if len(sys.argv)>1 else 6
def analyse(line,v,tot):
    d=D5(line,v); idx=d.index; n=len(d.cols)
    sg=[0]*n; om=[0]*n; inv=[0]*n; kind=[None]*n; cls=[0]*n
    for i,c in enumerate(d.cols):
        k,j,_,_=d.info(c); kind[i]=k; cls[i]=j; sg[i]=idx[sigma(d,c)]; om[i]=idx[omega(d,c)]
    for i in range(n): inv[sg[i]]=i
    typ=[None]*n
    for i in range(n):
        if kind[i]=='B':
            f=(kind[sg[i]]=='P')+(kind[inv[i]]=='P'); typ[i]='CBA'[f]
        else: typ[i]='G'
    for j in range(5):
        left=[i for i in range(n) if typ[i]=='C' and cls[i]==j]
        if not left: continue
        payer={}   # colouring index -> list of right nodes it represents
        for i in range(n):
            if typ[i]=='A' and cls[i]==j: payer.setdefault(i,[]).append(('A',i))
            if kind[i]=='P' and cls[i]==j: payer.setdefault(i,[]).append(('G',i))
            if kind[i]=='P' and kind[sg[i]]=='P':
                pair={cls[i],cls[sg[i]]}
                if pair=={(j+1)%5,(j+2)%5} or pair=={(j+3)%5,(j+4)%5}:
                    payer.setdefault(i,[]).append(('J',i)); payer.setdefault(sg[i],[]).append(('J',i))
        # BFS balls
        ball={}
        for c in left:
            dist={c:0}; dq=deque([c])
            while dq:
                u=dq.popleft()
                if dist[u]==KMAX: continue
                for w in (sg[u],inv[u],om[u]):
                    if w not in dist: dist[w]=dist[u]+1; dq.append(w)
            ball[c]=dist
        found=None
        for k in range(1,KMAX+1):
            G=nx.Graph(); L=[('L',c) for c in left]; G.add_nodes_from(L,bipartite=0)
            for c in left:
                for u,dd in ball[c].items():
                    if dd<=k and u in payer:
                        for r in payer[u]: G.add_edge(('L',c),r)
            M=bipartite.maximum_matching(G,top_nodes=L)
            if sum(1 for x in L if x in M)==len(left): found=k; break
        tot['fibres with locked colourings']+=1
        tot['radius %s'%(found if found else '>%d'%KMAX)]+=1
        if found is None or found>=5: print('  radius',found,line,'v=%d j=%d locked %d'%(v,j,len(left)))
if __name__=="__main__":
    tot=Counter()
    for ln in sys.stdin:
        ln=ln.strip()
        if not ln: continue
        rot=ln.split()[1].split(',')
        for v in range(len(rot)):
            if len(rot[v])==5: analyse(ln,v,tot)
    for k,v in sorted(tot.items()): print(k,v)
