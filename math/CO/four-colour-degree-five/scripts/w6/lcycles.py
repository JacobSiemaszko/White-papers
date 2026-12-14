# The lollipop graph L: nodes = rigid colourings (good or bad) = Hamiltonian leg-to-leg paths of the dual tangle;
# each node has two neighbours (lollipop keeping one end or the other). L is a union of cycles.
# Question: is there a cycle of L with no good colouring?
import sys
from collections import Counter
from lolli import *
SPL=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
def spine_any(Du,c):
    for (p,q),_ in SPL:
        cls=lambda x: c[x] in (p,q)
        legs=[t for t in range(5) if cls(t)!=cls((t+1)%5)]
        if len(legs)==2:
            return Du.path_of(c,p,q)
    return None
def run(args):
    st=Counter()
    for line,(n,rot) in graphs(args):
        for v in range(n):
            if len(rot[v])!=5: continue
            Du=Dual(n,rot,v); D=Disc(Du.m,Du.N); cols=colourings(Du.m,Du.N)
            rigid={}
            for c in cols:
                sp=spine_any(Du,c)
                if sp is not None: rigid[c]=sp
            if not rigid: continue
            st['cases with rigid colourings']+=1
            if not any(special(c) is None for c in rigid): st['CASES WITH RIGID BAD BUT NO RIGID GOOD']+=1
            seen=set()
            def nb(c):
                path,ls,le=rigid[c]; out=[]
                for pp,s0,e0 in ((path,ls,le),(path[::-1],le,ls)):
                    p2,e2,steps=Du.lollipop(pp,s0,e0); out.append(Du.colouring_of(p2,s0,e2))
                return out
            for c0 in rigid:
                if c0 in seen: continue
                # follow the cycle
                cyc=[c0]; seen.add(c0); prev=None; cur=c0
                while True:
                    a,b=nb(cur)
                    nxt=a if (prev is None or a!=prev) else b
                    if prev is not None and a==prev and b==prev: nxt=prev   # 2-cycle
                    if nxt==c0 and len(cyc)>=2: break
                    if nxt in seen:   # 2-cycle or already closed
                        break
                    cyc.append(nxt); seen.add(nxt); prev,cur=cur,nxt
                ng=sum(1 for c in cyc if special(c) is None); nbad=len(cyc)-ng
                st['cycles']+=1
                if ng==0:
                    st['CYCLES WITH NO GOOD COLOURING']+=1; st['  all-bad cycle length %d'%len(cyc)]+=1
                    if st['CYCLES WITH NO GOOD COLOURING']<=3: print('all-bad lollipop cycle, length',len(cyc),[D.typ(c) for c in cyc][:12],line,chr(97+v),flush=True)
                st['max cycle length']=max(st['max cycle length'],len(cyc))
                # longest run of consecutive bad colourings on the cycle
                if ng>0:
                    flags=[special(c) is not None for c in cyc]; L=len(flags); i0=flags.index(False); best=0; run=0
                    for k in range(1,L+1):
                        if flags[(i0+k)%L]: run+=1; best=max(best,run)
                        else: run=0
                    st['max bad run']=max(st['max bad run'],best)
    return st
if __name__=='__main__':
    st=run(sys.argv[1:]); print(sys.argv[1:],dict(sorted(st.items())))
