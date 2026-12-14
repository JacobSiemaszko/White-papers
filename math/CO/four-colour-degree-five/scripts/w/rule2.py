# Step 2b: uniform charging rule where the flow on a Kempe swap may depend on the ring signature AND the
# distance-to-good (number of swaps needed) of both endpoints. All swaps allowed, including interior ones.
import sys, random, itertools, numpy as np, pickle
from collections import defaultdict, deque
from scipy.optimize import linprog
import scipy.sparse as sp
from rulelib import canon_sig, analyse, SPL, first_occ, load, deep, R
USE_D=int(sys.argv[3]); USE_INT=int(sys.argv[4])
D=[([1,2,3,4,5],[tuple(map(int,f.split(','))) for f in deep.split()])]+load(int(sys.argv[1]),int(sys.argv[2]))
var={}; rows=set(); maxd=0; types=set()
def vid(k):
    if k not in var: var[k]=len(var)
    return var[k]
for ring,faces in D:
    A=defaultdict(set)
    for f in faces:
        if 0 in f: continue
        for x in f: A[x]|=set(f)-{x}
    order=list(ring); rest=set(A)-set(ring)
    while rest:
        x=max(rest,key=lambda y:len(A[y]&set(order))); order.append(x); rest.remove(x)
    pos={v:i for i,v in enumerate(order)}; N=[[pos[w] for w in A[v]] for v in order]; m=len(order)
    col=[0]*m; cols=[]
    def rec(i,mx):
        if i==m: cols.append(tuple(col)); return
        used={col[y] for y in N[i] if y<i}
        for c in range(min(mx+1,3)+1):
            if c not in used: col[i]=c; rec(i+1,max(mx,c))
    rec(0,-1); idx={c:i for i,c in enumerate(cols)}
    info=[analyse(order,N,c) for c in cols]
    good=[len(set(c[:R]))==3 for c in cols]
    def mlabel(ci,s,lab):
        L,comps=info[ci]; ringL=[[L[t][i] for i in range(R)] for t in range(3)]
        touch=lab in ringL[s]
        if touch: return canon_sig(cols[ci][:R],ringL,(s,lab))
        sig,mv=canon_sig(cols[ci][:R],ringL,(s,ringL[s][0]))   # interior: record only the split
        return sig,(mv[0],-1)
    edges=[[] for _ in cols]   # (neighbour, own label, neighbour label)
    for ci,c in enumerate(cols):
        L,comps=info[ci]
        for s in range(3):
            for lab,(side,comp) in enumerate(comps[s]):
                touch=any(u<R for u in comp)
                if not touch and not USE_INT: continue
                d=list(c)
                for u in comp: d[u]=side[0]+side[1]-d[u]
                e,pi=first_occ(d); cj=idx[e]
                for cc in range(4):
                    if cc not in pi: pi[cc]=len(pi)
                if cj==ci: continue
                # same vertex set is a component in cj; find its split there
                p0,p1=pi[side[0]],pi[side[1]]
                s2=next(t for t,(p,q) in enumerate(SPL) if set(p)=={p0,p1} or set(q)=={p0,p1})
                lab2=info[cj][0][s2][comp[0]]
                edges[ci].append((cj,mlabel(ci,s,lab),mlabel(cj,s2,lab2)))
    dist=[0 if g else -1 for g in good]; dq=deque(i for i,g in enumerate(good) if g)
    while dq:
        u=dq.popleft()
        for w,_,_ in edges[u]:
            if dist[w]<0: dist[w]=dist[u]+1; dq.append(w)
    for ci in range(len(cols)):
        if dist[ci]<0: dist[ci]=99
        maxd=max(maxd,dist[ci])
    dd=lambda i:(dist[i] if USE_D else (0 if good[i] else 1))
    for ci in range(len(cols)):
        out=[];inn=[]
        for cj,(sg1,m1),(sg2,m2) in edges[ci]:
            if not good[ci]: out.append(vid((sg1,dd(ci),m1,sg2,dd(cj),m2)))
            if not good[cj]: inn.append(vid((sg2,dd(cj),m2,sg1,dd(ci),m1)))
        rows.add((good[ci],tuple(sorted(out)),tuple(sorted(inn))))
        types.add((good[ci],dd(ci),canon_sig(cols[ci][:R],[[info[ci][0][t][i] for i in range(R)] for t in range(3)])[0]))
nv=len(var); r_i=[];c_i=[];v_i=[];bub=[];k=0
for g,out,inn in rows:
    if g:
        if not inn: continue
        for x in inn: r_i.append(k);c_i.append(x);v_i.append(1.0)
        bub.append(3.0)
    else:
        for x in out: r_i.append(k);c_i.append(x);v_i.append(-1.0)
        for x in inn: r_i.append(k);c_i.append(x);v_i.append(1.0)
        bub.append(-1.0)
    k+=1
M=sp.csr_matrix((v_i,(r_i,c_i)),shape=(k,nv))
res=linprog(np.ones(nv),A_ub=M,b_ub=np.array(bub),bounds=(0,None),method='highs')
print("use_distance=%d use_interior=%d discs=%d colouring-types=%d variables=%d constraints=%d max distance=%d  ->  %s"%(USE_D,USE_INT,len(D),len(types),nv,k,maxd,"FEASIBLE" if res.status==0 else "infeasible"),flush=True)
if res.status==0:
    x=res.x; nz=[(v,kk) for kk,v in zip(var,x[[var[kk] for kk in var]]) if v>1e-9]
    print("  nonzero weights:",len(nz),"largest:",round(max(v for v,_ in nz),3))
    pickle.dump((var,res.x,rows),open('rule2_%d%d.pkl'%(USE_D,USE_INT),'wb'))
