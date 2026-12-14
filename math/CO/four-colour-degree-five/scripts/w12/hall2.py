# Weighted Hall test for conjecture D in matching form: 2 tokens per deeply locked colouring, slots = (good colouring, unjoined pair).
# Network: one pattern-preserving swap variant (9 of them), then the proved pairings to slots.
import sys, json
sys.path.insert(0,'/home/claude/w4')
from lib import *
import networkx as nx
def slots(D,N,c):
    t=D.typ(c); j=special(c); out=[]
    n0,n1,n2,n3,n4=[(j+k)%5 for k in range(5)]; a,b,cc,d=c[n0],c[n1],c[n2],c[n3]
    if t in('A','B1','B2'):
        K=comp(N,c,n2,a,cc)
        if n0 not in K: out.append((canon(flip(c,K,a,cc)),frozenset((n0,n2))))
        K=comp(N,c,n3,a,d)
        if n0 not in K: out.append((canon(flip(c,K,a,d)),frozenset((n0,n3))))
    elif t=='Ck':
        g=flip(flip(c,comp(N,c,n1,b,d),b,d),comp(N,c,n4,b,cc),b,cc); g=canon(g)
        out+= [(g,frozenset((n1,n3))),(g,frozenset((n2,n4)))]
    elif t in('Ci','Cs'):
        c1=flip(c,comp(N,c,n1,b,d),b,d)
        if D.typ(c1) in('B1','B2','A'): out+=slots(D,N,c1)
        c4=flip(c,comp(N,c,n4,b,cc),b,cc)
        if D.typ(c4) in('B1','B2','A'): out+=slots(D,N,c4)
    return out
def variants(D,c):
    j=special(c); r=[c[(j+t)%5] for t in range(5)]; a,b,cc,d=r[0],r[1],r[2],r[3]
    res=[]
    for (p,q),(p2,q2) in (((a,b),(cc,d)),((a,cc),(b,d)),((a,d),(b,cc))):
        x=D.iota(c,p,q); y=D.iota(c,p2,q2); z=D.iota(x,p2,q2)
        res+=[x,y,z]
    return res
DEPTH=int(__import__('os').environ.get('DEPTH','2'))
def rot2(D,N,c):
    j=special(c); n0,n1,n2,n3,n4=[(j+k)%5 for k in range(5)]; a,b,cc,d=c[n0],c[n1],c[n2],c[n3]
    if D.typ(c) not in('Cd','Ci','Cs','Ck'): return []
    return [flip(c,comp(N,c,n1,b,d),b,d), flip(c,comp(N,c,n4,b,cc),b,cc)]
def analyse(line,n,rot,v,dump=None):
    m,N,keep=disc(n,rot,v); D=Disc(m,N); cols=colourings(m,N)
    deep=[c for c in cols if special(c) is not None and D.typ(c)=='Cd']
    if not deep: return None
    G=nx.DiGraph(); allslots=set()
    edges={}
    for i,c in enumerate(deep):
        G.add_edge('s',('d',i),capacity=2); S=set()
        fr={c}; seen={c}
        for depth in range(DEPTH):
            nx_=set()
            for c1 in fr:
                for c2 in variants(D,c1)+rot2(D,N,c1):
                    if c2 in seen: continue
                    seen.add(c2)
                    if special(c2) is None: continue
                    if D.typ(c2)!='Cd': S|=set(slots(D,N,c2))
                    else: nx_.add(c2)
            fr=nx_
        edges[i]=S
        for sl in S: G.add_edge(('d',i),sl,capacity=1); G.add_edge(sl,'t',capacity=1)
    val=nx.maximum_flow_value(G,'s','t') if G.has_node('t') else 0
    cnt={}
    for c in cols: cnt[D.typ(c)]=cnt.get(D.typ(c),0)+1
    if dump:
        json.dump(dict(plantri=line,vertex=v,ring=[keep[i] for i in range(5)],order=keep,counts=cnt,
            colourings=[dict(id=i,colours=list(c),type=D.typ(c)) for i,c in enumerate(cols)],
            deep=[dict(colouring=list(c),slots=[[list(g),sorted(p)] for g,p in sorted(edges[i],key=str)]) for i,c in enumerate(deep)]),open(dump,'w'))
    return len(deep),val,cnt
if __name__=='__main__':
    tot=dict(cases=0,deep=0,need=0,flow=0,full=0)
    for nn in sys.argv[1:]:
        for line,(n,rot) in graphs(['-m5','-a',nn]):
            for v in range(n):
                if len(rot[v])!=5: continue
                r=analyse(line,n,rot,v)
                if not r: continue
                k,val,cnt=r; tot['cases']+=1; tot['deep']+=k; tot['need']+=2*k; tot['flow']+=val; tot['full']+=(val==2*k)
                if nn=='17' and cnt.get('Cd',0)==20 and cnt.get('A',0)==10: 
                    analyse(line,n,rot,v,dump='errera_pole.json'); print('Errera pole:',cnt,'tokens',2*k,'matched',val)
        print(nn,tot,flush=True)
