# Matching test with one more kind of edge: Thomason's lollipop rotation for colourings that are rigid in the split ab|cd.
import sys; sys.path.insert(0,'/home/claude/w4'); sys.path.insert(0,'/home/claude/w6')
from lib import *
from lolli import Dual
from hall import slots, variants
import networkx as nx
from collections import Counter
def gslots(D,c):
    t=D.typ(c); r=c[:5]; u=[k for k in range(5) if r[(k+1)%5]==r[(k+3)%5] and r[(k+2)%5]==r[(k+4)%5]][0]
    out=[]
    if t.startswith('G00') or t=='G01': out.append((c,frozenset(((u+1)%5,(u+3)%5))))
    if t.startswith('G00') or t=='G10': out.append((c,frozenset(((u+2)%5,(u+4)%5))))
    return out
def anyslots(D,N,c):
    if special(c) is None: return gslots(D,c)
    return slots(D,N,c) if D.typ(c)!='Cd' else []
def lolli_nb(Du,c):
    j=special(c); r=[c[(j+t)%5] for t in range(5)]
    sp=Du.path_of(c,r[0],r[1])
    if sp is None: return []
    path,ls,le=sp; out=[]
    for pp,s0,e0 in ((path,ls,le),(path[::-1],le,ls)):
        res=Du.lollipop(pp,s0,e0)
        if res is None: continue
        p2,e2,steps=res; c2=Du.colouring_of(p2,s0,e2)
        if c2 is not None: out.append(c2)
    return out
if __name__=="__main__": tot=Counter()
for nn in (sys.argv[1:] if __name__=="__main__" else []):
    for line,(n,rot) in graphs(['-m5','-a',nn]):
        for v in range(n):
            if len(rot[v])!=5: continue
            Du=Dual(n,rot,v); m,N=Du.m,Du.N; D=Disc(m,N); cols=colourings(m,N)
            deep=[c for c in cols if special(c) is not None and D.typ(c)=='Cd']
            if not deep: continue
            G=nx.DiGraph(); zero=0
            for i,c in enumerate(deep):
                G.add_edge('s',('d',i),capacity=2); S=set()
                for c2 in variants(D,c)+lolli_nb(Du,c):
                    S|=set(anyslots(D,N,c2))
                if not S: zero+=1
                for sl in S: G.add_edge(('d',i),sl,capacity=1); G.add_edge(sl,'t',capacity=1)
            val=nx.maximum_flow_value(G,'s','t') if G.has_node('t') else 0
            tot['cases']+=1; tot['tokens']+=2*len(deep); tot['matched']+=val; tot['full']+=(val==2*len(deep)); tot['deep_no_slot']+=zero
    print(nn,dict(tot),flush=True)
