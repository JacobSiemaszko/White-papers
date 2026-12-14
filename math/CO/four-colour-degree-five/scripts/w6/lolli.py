# Rigid colourings = Hamiltonian paths in the dual cubic tangle (y-z path through every triangle, chords = x).
# Thomason's lollipop: Hamiltonian paths with a fixed start leg are paired up canonically. What does the partner look like?
import sys
from collections import Counter, deque
from lib import *

def faces_of(n,rot,v):
    F=set()
    for u in range(n):
        r=rot[u]; k=len(r)
        for i in range(k):
            a,b=r[i],r[(i+1)%k]
            f=tuple(sorted((u,a,b)))
            F.add(f)
    return [f for f in F if v not in f]

class Dual:
    def __init__(s,n,rot,v):
        s.m,s.N,s.keep=disc(n,rot,v); idx={u:i for i,u in enumerate(s.keep)}
        s.faces=[tuple(sorted(idx[x] for x in f)) for f in faces_of(n,rot,v)]
        s.nf=len(s.faces)
        edge={}
        for i,f in enumerate(s.faces):
            for a,b in ((f[0],f[1]),(f[0],f[2]),(f[1],f[2])):
                edge.setdefault((a,b),[]).append(i)
        s.edge=edge
        s.adj=[dict() for _ in range(s.nf)]     # face -> {neighbour face: primal edge}
        s.leg={}                                # face -> list of ring edge indices t (edge (t,t+1))
        for (a,b),fs in edge.items():
            if len(fs)==2:
                s.adj[fs[0]][fs[1]]=(a,b); s.adj[fs[1]][fs[0]]=(a,b)
            else:
                assert a<5 and b<5
                t=a if (a+1)%5==b else b
                s.leg.setdefault(fs[0],[]).append(t)
        s.legface={t:f for f,ts in s.leg.items() for t in ts}
    def path_of(s,c,p,q):
        """spine of a colouring: dual path through the triangles, crossing every edge between the {p,q}-class and the rest.
        returns (list of faces, start leg, end leg) or None if not a single Hamiltonian path."""
        cls=lambda x: c[x] in (p,q)
        cut=lambda a,b: cls(a)!=cls(b)
        legs=[t for t in range(5) if cut(t,(t+1)%5)]
        if len(legs)!=2: return None
        f=s.legface[legs[0]]; path=[f]; prev=None
        while True:
            nxt=[g for g,e in s.adj[f].items() if g!=prev and cut(*e)]
            if not nxt: break
            if len(nxt)>1: return None
            prev,f=f,nxt[0]; path.append(f)
            if len(path)>s.nf: return None
        if len(path)!=s.nf or len(set(path))!=s.nf: return None
        if legs[1] not in s.leg.get(path[-1],[]): return None
        return path,legs[0],legs[1]
    def colouring_of(s,path,start,end):
        """primal colouring (canonical) whose spine is the given Hamiltonian dual path from leg start to leg end"""
        cutE=set()
        for i in range(len(path)-1): cutE.add(s.adj[path[i]][path[i+1]])
        cutE.add(tuple(sorted((start,(start+1)%5)))); cutE.add(tuple(sorted((end,(end+1)%5))))
        col=[-1]*s.m; comp=[-1]*s.m; k=0
        for r in range(s.m):
            if comp[r]>=0: continue
            comp[r]=k; col[r]=0; dq=deque([r])
            while dq:
                x=dq.popleft()
                for y in s.N[x]:
                    if tuple(sorted((x,y))) in cutE: continue
                    if comp[y]<0: comp[y]=k; col[y]=1-col[x]; dq.append(y)
                    elif col[y]==col[x]: return None
            k+=1
        if k!=2: return None
        return canon(tuple(2*comp[x]+col[x] for x in range(s.m)))
    def lollipop(s,path,start,endleg):
        """partner of the Hamiltonian path (fixed start leg) under Thomason's lollipop; returns (path, end leg, steps)"""
        path=list(path); t=path[-1]
        other=[x for x in s.leg.get(t,[]) if x!=endleg and not (len(path)==1 and x==start)]
        if other: return path,other[0],0
        back=None; steps=0
        while True:
            t=path[-1]
            if steps>0:
                legs=s.leg.get(t,[])
                if legs: return path,legs[0],steps
            cand=[g for g in s.adj[t] if g!=path[-2] and g!=back]
            if len(cand)!=1: return None
            g=cand[0]; k=path.index(g)
            path=path[:k+1]+path[k+1:][::-1]
            back=g; steps+=1
            if steps>1000000: return None

def run(args):
    stats=Counter(); ex=[]
    for line,(n,rot) in graphs(args):
        for v in range(n):
            if len(rot[v])!=5: continue
            Du=Dual(n,rot,v); D=Disc(Du.m,Du.N); cols=colourings(Du.m,Du.N)
            for c in cols:
                j=special(c)
                if j is None: continue
                t=D.typ(c)
                r=[c[(j+u)%5] for u in range(5)]
                sp=Du.path_of(c,r[0],r[1])
                if sp is None: continue
                path,ls,le=sp
                stats['rho-rigid bad '+t]+=1
                back=Du.colouring_of(path,ls,le)
                if back!=c: stats['ROUNDTRIP FAIL']+=1; continue
                for which,(pp,st) in enumerate(((path,ls),(path[::-1],le))):
                    res=Du.lollipop(pp,st,(le if which==0 else ls))
                    if res is None: stats['lollipop failed']+=1; continue
                    p2,e2,steps=res
                    c2=Du.colouring_of(p2,st,e2)
                    if c2 is None: stats['partner not a colouring']+=1; continue
                    r3=Du.lollipop(p2,st,e2)
                    if r3 is None or Du.colouring_of(r3[0],st,r3[1])!=c: stats['NOT AN INVOLUTION']+=1
                    t2=D.typ(c2)
                    stats[('%s -> %s'%(t,t2[:1] if t2[0]=='G' else t2))]+=1
                    if t=='Cd':
                        stats['deep: partner '+('good' if t2[0]=='G' else t2)]+=1
                        stats['deep: lollipop length %d'%min(steps,6)]+=1
                if t=='Cd':
                    a=Du.lollipop(path,ls,le); b=Du.lollipop(path[::-1],le,ls)
                    ts=[]
                    for res,st in ((a,ls),(b,le)):
                        if res is None: ts.append('?'); continue
                        c2=Du.colouring_of(res[0],st,res[1]); ts.append(D.typ(c2) if c2 else '?')
                    esc=any(x!='Cd' for x in ts)
                    stats['deep rigid: some lollipop partner not deep' if esc else 'deep rigid: BOTH partners deep']+=1
    return stats
if __name__=='__main__':
    st=run(sys.argv[1:])
    print(sys.argv[1:])
    for k in sorted(st,key=str): print('   ',k,st[k])
