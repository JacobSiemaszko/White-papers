# Matching test with swaps + path rotations (lollipop) for all three colour splits; splits ac|bd and ad|bc use a cap triangle.
import sys; sys.path.insert(0,'/home/claude/w4')
from lib import *
from hall import slots, variants
from hall3 import gslots
import networkx as nx
from collections import Counter, deque
class Tangle:
    def __init__(s,m,N,tris,ring):
        s.m=m; s.N=N; s.tris=tris; s.ring=ring
        e2f={}
        for i,t in enumerate(tris):
            for a in t:
                for b in t:
                    if a<b: e2f.setdefault((a,b),[]).append(i)
        s.adj=[{} for _ in tris]; s.leg=[[] for _ in tris]; s.legface={}
        for e,fs in e2f.items():
            if len(fs)==2: s.adj[fs[0]][fs[1]]=e; s.adj[fs[1]][fs[0]]=e
            else: s.leg[fs[0]].append(e); s.legface[e]=fs[0]
    def path_of(s,c,p,q):
        cls=lambda x: c[x] in (p,q)
        legs=[e for e in s.legface if cls(e[0])!=cls(e[1])]
        if len(legs)!=2: return None
        f=s.legface[legs[0]]; path=[f]; prev=None
        while True:
            nxt=[g for g,e in s.adj[f].items() if g!=prev and cls(e[0])!=cls(e[1])]
            if not nxt: break
            if len(nxt)>1: return None
            prev,f=f,nxt[0]; path.append(f)
            if len(path)>len(s.tris): return None
        if len(set(path))!=len(s.tris) or legs[1] not in s.leg[path[-1]]: return None
        return path,legs[0],legs[1]
    def colouring_of(s,path,start,end):
        cut={s.adj[path[i]][path[i+1]] for i in range(len(path)-1)}|{start,end}
        col=[-1]*s.m; cp=[-1]*s.m; k=0
        for r in range(s.m):
            if cp[r]>=0: continue
            cp[r]=k; col[r]=0; dq=deque([r])
            while dq:
                x=dq.popleft()
                for y in s.N[x]:
                    if (min(x,y),max(x,y)) in cut: continue
                    if cp[y]<0: cp[y]=k; col[y]=1-col[x]; dq.append(y)
                    elif col[y]==col[x]: return None
            k+=1
        if k!=2: return None
        return canon(tuple(2*cp[x]+col[x] for x in range(s.m)))
    def lollipop(s,path,start,endleg):
        path=list(path); t=path[-1]
        other=[x for x in s.leg[t] if x!=endleg and not (len(path)==1 and x==start)]
        if other: return path,other[0]
        back=None; steps=0
        while True:
            t=path[-1]
            if steps>0 and s.leg[t]:
                l=[x for x in s.leg[t] if not (t==path[0] and x==start)]
                if l: return path,l[0]
            cand=[g for g in s.adj[t] if g!=path[-2] and g!=back]
            if len(cand)!=1: return None
            g=cand[0]; k=path.index(g); path=path[:k+1]+path[k+1:][::-1]; back=g; steps+=1
            if steps>100000: return None
def triangles(n,rot,v,keep):
    idx={u:i for i,u in enumerate(keep)}; T=set()
    for x in range(n):
        d=len(rot[x])
        for k in range(d):
            t={x,rot[x][k],rot[x][(k+1)%d]}
            if v not in t: T.add(frozenset(idx[u] for u in t))
    return T
def lolli_all(m,N,T,c):
    j=special(c); n0,n1,n2,n3,n4=[(j+k)%5 for k in range(5)]; a,b,cc,d=c[n0],c[n1],c[n2],c[n3]
    out=[]
    for (p,q),cap in (((a,b),None),((a,cc),(n1,n2,n3)),((a,d),(n2,n3,n4))):
        N2=[list(x) for x in N]; T2=set(T)
        if cap:
            x,y=cap[0],cap[2]
            if y in N2[x]: continue
            N2[x].append(y); N2[y].append(x); T2.add(frozenset(cap))
        tg=Tangle(m,N2,sorted(T2,key=sorted),None)
        sp=tg.path_of(c,p,q)
        if sp is None: continue
        path,ls,le=sp
        for pp,s0,e0 in ((path,ls,le),(path[::-1],le,ls)):
            res=tg.lollipop(pp,s0,e0)
            if res is None: continue
            c2=tg.colouring_of(res[0],s0,res[1])
            if c2 is not None and c2!=c: out.append(c2)
    return out
if __name__=='__main__':
    tot=Counter()
    for nn in sys.argv[1:]:
        for line,(n,rot) in graphs(['-m5','-a',nn]):
            for v in range(n):
                if len(rot[v])!=5: continue
                m,N,keep=disc(n,rot,v); D=Disc(m,N); cols=colourings(m,N); T=triangles(n,rot,v,keep)
                deep=[c for c in cols if special(c) is not None and D.typ(c)=='Cd']
                if not deep: continue
                G=nx.DiGraph(); zero=0
                for i,c in enumerate(deep):
                    G.add_edge('s',('d',i),capacity=2); S=set()
                    for c2 in variants(D,c)+lolli_all(m,N,T,c):
                        if len(set(c2[:5]))<3: continue
                        if special(c2) is None: S|=set(gslots(D,c2))
                        elif D.typ(c2)!='Cd': S|=set(slots(D,N,c2))
                    if not S: zero+=1
                    for sl in S: G.add_edge(('d',i),sl,capacity=1); G.add_edge(sl,'t',capacity=1)
                val=nx.maximum_flow_value(G,'s','t') if G.has_node('t') else 0
                tot['cases']+=1; tot['tokens']+=2*len(deep); tot['matched']+=val; tot['full']+=(val==2*len(deep)); tot['deep_no_slot']+=zero
        print(nn,dict(tot),flush=True)
