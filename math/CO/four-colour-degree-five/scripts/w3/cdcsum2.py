import sys, subprocess, itertools
import networkx as nx
from collections import Counter
from cdcsum import parse, dual_cubic, count4, chrom_at

def cdc_sum(G):
    ok,emb=nx.check_planarity(G)
    rot={v:list(emb.neighbors_cw_order(v)) for v in G.nodes()}
    edges=[tuple(sorted(e)) for e in G.edges()]
    eidx={e:i for i,e in enumerate(edges)}
    total=0; detail=Counter(); ncirc=0
    m=len(edges)
    for sig in range(1<<m):
        seen=set(); cycles=set(); good=True
        for (x,y) in edges:
            for (u,v) in ((x,y),(y,x)):
                for o in (1,-1):
                    if (u,v,o) in seen: continue
                    vs=[]; es=[]; a,b,oo=u,v,o
                    while (a,b,oo) not in seen:
                        seen.add((a,b,oo)); vs.append(a)
                        e=eidx[(a,b) if a<b else (b,a)]; es.append(e)
                        o2=-oo if (sig>>e)&1 else oo
                        r=rot[b]; i=r.index(a); c=r[(i+o2)%3]
                        a,b,oo=b,c,o2
                    if len(set(vs))!=len(vs): good=False; break
                    cycles.add(frozenset(es))
                if not good: break
            if not good: break
        if not good: continue
        fl=list(cycles); nv=len(fl)
        # sanity: every edge in exactly two cycles
        cnt=Counter(e for c in fl for e in c)
        if any(cnt[e]!=2 for e in range(m)): continue
        ncirc+=1
        adjm=[0]*nv
        for i in range(nv):
            for j in range(i+1,nv):
                if fl[i]&fl[j]: adjm[i]|=1<<j; adjm[j]|=1<<i
        val=chrom_at(tuple(adjm),nv,-2)
        total+=val; detail[nv]+=1
    return total,ncirc,detail

if __name__=='__main__':
    N=int(sys.argv[1])
    out=subprocess.run(['/home/claude/bin_plantri','-a',str(N)],capture_output=True,text=True).stdout
    bad=0;cases=0
    for line in out.splitlines():
        if not line.strip(): continue
        n,rot=parse(line)
        G=dual_cubic(n,rot)
        tait=count4(n,rot)//4
        tot,ncirc,detail=cdc_sum(G)
        V=G.number_of_nodes()
        expect=(-1)**(V//2)*2**V*tait
        cases+=1
        if tot!=expect: bad+=1
        print(line.strip(),'|V|=%d Tait=%d circuit double covers=%d  sum=%d expected=%d %s'%(V,tait,ncirc,tot,expect,'OK' if tot==expect else 'MISMATCH'),'by #circuits:',sorted(detail.items()))
    print('n=%d graphs=%d mismatches=%d'%(N,cases,bad))
