# Check:  sum over circuit double covers C of a planar cubic graph G of P(K_C, -2)  ==  (-1)^{|V|/2} 2^{|V|} * Tait(G)
# K_C = intersection graph of the circuits.  Circuit double covers of a cubic graph = embeddings (rotation + edge twists)
# whose face walks are all simple cycles.
import sys, subprocess, itertools
import networkx as nx
from functools import lru_cache

def parse(line):
    parts=line.split(); n=int(parts[0])
    rot=[[ord(ch)-97 for ch in r] for r in parts[1].split(',')]
    return n,rot

def tri_faces(n,rot):
    pos=[{w:i for i,w in enumerate(r)} for r in rot]
    seen=set(); F=[]
    for u in range(n):
        for w in rot[u]:
            if (u,w) in seen: continue
            f=[];a,b=u,w
            while (a,b) not in seen:
                seen.add((a,b)); f.append(a)
                i=pos[b][a]; x=rot[b][(i+1)%len(rot[b])]
                a,b=b,x
            F.append(tuple(f))
    return F

def dual_cubic(n,rot):
    F=tri_faces(n,rot)
    G=nx.Graph()
    edge_faces={}
    for i,f in enumerate(F):
        for a,b in ((f[0],f[1]),(f[1],f[2]),(f[2],f[0])):
            edge_faces.setdefault(frozenset((a,b)),[]).append(i)
    for e,fs in edge_faces.items():
        G.add_edge(fs[0],fs[1])
    return G

def count4(n,rot):
    adj=[set(r) for r in rot]; col=[0]*n; cnt=0
    def rec(i,mx):
        nonlocal cnt
        if i==n: cnt+=1; return
        used={col[j] for j in adj[i] if j<i}
        for c in range(min(mx+1,3)+1):
            if c not in used:
                col[i]=c; rec(i+1,max(mx,c))
    rec(0,-1)
    return cnt*24

def chrom_at(adjmask,nv,q):
    # P(G,q) = sum_k a_k q(q-1)...(q-k+1); a_k via DP over subsets
    full=(1<<nv)-1
    indep=[False]*(1<<nv); indep[0]=True
    for m in range(1,1<<nv):
        low=(m&-m).bit_length()-1
        rest=m&(m-1)
        indep[m]=indep[rest] and not (adjmask[low]&rest)
    @lru_cache(maxsize=None)
    def ways(mask):
        # polynomial in k as dict k->count of partitions of mask into k independent sets
        if mask==0: return {0:1}
        low=mask&-mask; rest=mask^low; out={}
        sub=rest
        while True:
            I=sub|low
            if indep[I]:
                for k,c in ways(mask^I).items():
                    out[k+1]=out.get(k+1,0)+c
            if sub==0: break
            sub=(sub-1)&rest
        return out
    tot=0
    for k,c in ways(full).items():
        ff=1
        for t in range(k): ff*=(q-t)
        tot+=c*ff
    return tot

def cdc_sum(G):
    ok,emb=nx.check_planarity(G)
    nodes=sorted(G.nodes()); rot={v:list(emb.neighbors_cw_order(v)) for v in nodes}
    edges=[tuple(sorted(e)) for e in G.edges()]
    Tr=nx.minimum_spanning_tree(G); tree=set(tuple(sorted(e)) for e in Tr.edges())
    cot=[e for e in edges if e not in tree]
    total=0; ncirc=0; detail=[]
    for bits in itertools.product((0,1),repeat=len(cot)):
        tw={e:0 for e in edges}
        for e,b in zip(cot,bits): tw[e]=b
        # trace faces: state (v, came_from u, orientation o)
        seen=set(); faces=[]; good=True
        for (u,v) in [(a,b) for a,b in edges]+[(b,a) for a,b in edges]:
            for o in (1,-1):
                if (u,v,o) in seen: continue
                walk=[]; a,b,oo=u,v,o
                while (a,b,oo) not in seen:
                    seen.add((a,b,oo)); seen.add((b,a,-oo if False else None)) if False else None
                    walk.append((a,b))
                    # arrive at b from a with orientation oo (possibly flipped by twist of edge ab)
                    if tw[tuple(sorted((a,b)))]: oo=-oo
                    r=rot[b]; i=r.index(a); c=r[(i+oo)%3]
                    a,b=b,c
                faces.append(walk)
        # each face traced twice (two directions); dedupe by edge multiset+vertex cyclic sequence
        uniq={}
        for w in faces:
            key=frozenset(tuple(sorted(e)) for e in w)
            uniq.setdefault((key,len(w)),w)
        fl=list(uniq.values())
        # verify double cover
        cnt={}
        for w in fl:
            vs=[a for a,b in w]
            if len(set(vs))!=len(vs): good=False
            for a,b in w:
                e=tuple(sorted((a,b))); cnt[e]=cnt.get(e,0)+1
        if not good: continue
        if any(cnt.get(e,0)!=2 for e in edges): continue   # safety
        ncirc+=1
        nv=len(fl); es=[frozenset(tuple(sorted(e)) for e in w) for w in fl]
        adjm=[0]*nv
        for i in range(nv):
            for j in range(i+1,nv):
                if es[i]&es[j]: adjm[i]|=1<<j; adjm[j]|=1<<i
        val=chrom_at(tuple(adjm),nv,-2)
        total+=val; detail.append((nv,val))
    return total,ncirc,len(cot),detail

if __name__=='__main__':
    N=int(sys.argv[1])
    out=subprocess.run(['/home/claude/bin_plantri','-a',str(N)],capture_output=True,text=True).stdout
    bad=0;cases=0
    for line in out.splitlines():
        if not line.strip(): continue
        n,rot=parse(line)
        G=dual_cubic(n,rot)
        tait=count4(n,rot)//4
        tot,ncirc,b,detail=cdc_sum(G)
        V=G.number_of_nodes()
        expect=(-1)**(V//2)*2**V*tait
        cases+=1
        if tot!=expect: bad+=1
        if cases<=4 or tot!=expect:
            from collections import Counter
            print(line.strip(),'|V|=%d Tait=%d embeddings=%d circular=%d  sum=%d expected=%d'%(V,tait,2**b,ncirc,tot,expect), 'by #faces:',sorted(Counter(nv for nv,_ in detail).items()))
    print('n=%d graphs=%d mismatches=%d'%(N,cases,bad))
