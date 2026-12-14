import sys, itertools
from lib import *
from collections import defaultdict
def ff(q,k):
    r=1
    for i in range(k): r*=(q-i)
    return r
def chrom(nv, adjset):
    """returns list a_k = partitions into k independent sets"""
    a=defaultdict(int); blocks=[]
    def rec(i):
        if i==nv: a[len(blocks)]+=1; return
        for b in blocks:
            if all(w not in adjset[i] for w in b):
                b.append(i); rec(i+1); b.pop()
        blocks.append([i]); rec(i+1); blocks.pop()
    rec(0)
    return a
def P(a,q): return sum(c*ff(q,k) for k,c in a.items())
def tait(edges, nv):
    inc=[[] for _ in range(nv)]
    for i,(u,v) in enumerate(edges): inc[u].append(i); inc[v].append(i)
    col=[-1]*len(edges); cnt=0
    def rec(i):
        nonlocal cnt
        if i==len(edges): cnt+=1; return
        u,v=edges[i]
        used={col[e] for e in inc[u]+inc[v] if col[e]>=0}
        for c in range(3):
            if c not in used: col[i]=c; rec(i+1); col[i]=-1
    rec(0); return cnt
def cdcsums(edges, nv):
    E=len(edges)
    inc=[[] for _ in range(nv)]
    for i,(u,v) in enumerate(edges): inc[u].append(i); inc[v].append(i)
    assert all(len(x)==3 for x in inc)
    # pass id: (vertex, k) = pass avoiding edge inc[vertex][k]
    # for edge e at vertex t: two passes containing e: those avoiding the other two edges
    def passes(t,e):
        return [(t,k) for k in range(3) if inc[t][k]!=e]
    s3=0; sm2=0; ncdc=0; bygenus=defaultdict(int)
    for bits in range(1<<E):
        link={}  # (pass, edge) -> (pass)
        for e,(u,v) in enumerate(edges):
            pu=passes(u,e); pv=passes(v,e)
            if (bits>>e)&1: pv=pv[::-1]
            for a,b in zip(pu,pv):
                link[(a,e)]=b; link[(b,e)]=a
        seen=set(); faces=[]; ok=True
        for t in range(nv):
            for k in range(3):
                if (t,k) in seen: continue
                # trace
                cur=(t,k); es=[x for x in inc[t] if x!=inc[t][k]]
                ein=es[0]; walk=[]; vs=set()
                while True:
                    if cur in seen: break
                    seen.add(cur)
                    if cur[0] in vs: ok=False
                    vs.add(cur[0])
                    eout=[x for x in inc[cur[0]] if x!=inc[cur[0]][cur[1]] and x!=ein][0]
                    walk.append(eout)
                    cur=link[(cur,eout)]; ein=eout
                faces.append(frozenset(walk))
                if not ok: break
            if not ok: break
        if not ok: continue
        ncdc+=1
        nf=len(faces)
        adjs=[set() for _ in range(nf)]
        for i in range(nf):
            for j in range(i+1,nf):
                if faces[i]&faces[j]: adjs[i].add(j); adjs[j].add(i)
        a=chrom(nf,adjs)
        s3+=P(a,3); sm2+=P(a,-2)
        bygenus[2-(nv-E+nf)]+=1
    return ncdc,s3,sm2,dict(bygenus)
def dual(tris):
    eid={}; edges=[]
    et=defaultdict(list)
    for i,t in enumerate(tris):
        for k in range(3): et[frozenset((t[k],t[(k+1)%3]))].append(i)
    for e,(a,b) in et.items(): edges.append((a,b))
    return edges,len(tris)
if __name__=='__main__':
    for n in map(int,sys.argv[1:]):
        gs=plantri(n)
        for gi,adj in enumerate(gs):
            if n==8 and gi not in (0,6,9,13): continue
            edges,nv=dual(tris_from_rot(adj))
            T=tait(edges,nv)
            ncdc,s3,sm2,bg=cdcsums(edges,nv)
            print(n,gi,'V',nv,'Tait',T,'CDCs',ncdc,'by Euler genus',bg,'sum P(3)',s3,'sum P(-2)',sm2,'(-4)^(V/2)*Tait',(-4)**(nv//2)*T, 'OK' if (s3==T and sm2==(-4)**(nv//2)*T) else 'MISMATCH'); sys.stdout.flush()
    # non-planar: K33 and Petersen
    k33=[(i,3+j) for i in range(3) for j in range(3)]
    pet=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(5+i,5+(i+2)%5) for i in range(5)]
    for name,ed,nv in (('K33',k33,6),('Petersen',pet,10)):
        T=tait(ed,nv); ncdc,s3,sm2,bg=cdcsums(ed,nv)
        print(name,'Tait',T,'CDCs',ncdc,bg,'sum P(3)',s3,'sum P(-2)',sm2,'(-4)^(V/2)Tait',(-4)**(nv//2)*T)
