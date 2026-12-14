import sys, subprocess
import networkx as nx, sympy as sp
from collections import Counter
from functools import lru_cache
from cdcsum import parse, dual_cubic, count4

k=sp.symbols('k')
def chrom_poly_minus(adjmask,nv):
    # returns P(K, -k) as sympy polynomial in k
    indep=[False]*(1<<nv); indep[0]=True
    for m in range(1,1<<nv):
        low=(m&-m).bit_length()-1; rest=m&(m-1)
        indep[m]=indep[rest] and not (adjmask[low]&rest)
    @lru_cache(maxsize=None)
    def ways(mask):
        if mask==0: return {0:1}
        low=mask&-mask; rest=mask^low; out={}
        sub=rest
        while True:
            I=sub|low
            if indep[I]:
                for j,c in ways(mask^I).items(): out[j+1]=out.get(j+1,0)+c
            if sub==0: break
            sub=(sub-1)&rest
        return out
    tot=0
    for j,c in ways((1<<nv)-1).items():
        ff=1
        for t in range(j): ff*=(-k-t)
        tot+=c*ff
    return sp.expand(tot)

def all_cdcs(G):
    ok,emb=nx.check_planarity(G)
    rot={v:list(emb.neighbors_cw_order(v)) for v in G.nodes()}
    edges=[tuple(sorted(e)) for e in G.edges()]
    eidx={e:i for i,e in enumerate(edges)}; m=len(edges); res=[]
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
        if good: res.append(list(cycles))
    return res

def ppoly(G):
    tot=0
    for fl in all_cdcs(G):
        nv=len(fl); adjm=[0]*nv
        for i in range(nv):
            for j in range(i+1,nv):
                if fl[i]&fl[j]: adjm[i]|=1<<j; adjm[j]|=1<<i
        tot+=chrom_poly_minus(tuple(adjm),nv)
    return sp.expand(tot)

if __name__=='__main__':
    for N in range(4,int(sys.argv[1])+1):
        out=subprocess.run(['/home/claude/bin_plantri','-a',str(N)],capture_output=True,text=True).stdout
        for line in out.splitlines():
            if not line.strip(): continue
            n,rot=parse(line); G=dual_cubic(n,rot); tait=count4(n,rot)//4
            p=ppoly(G); h=G.number_of_nodes()//2
            print(line.strip(),' h=%d Tait=%d'%(h,tait))
            print('   p(k) =',sp.factor(p))
            print('   p(-3)=%s  p(2)=%s  (-4)^h*T=%s   p(1)=%s p(3)=%s p(-4)=%s p(-5)=%s'%(p.subs(k,-3),p.subs(k,2),(-4)**h*tait,p.subs(k,1),p.subs(k,3),p.subs(k,-4),p.subs(k,-5)))
            q=sp.factor(sp.expand(p.subs(k,-1-k)))
            print('   p(-1-k) =',q)
