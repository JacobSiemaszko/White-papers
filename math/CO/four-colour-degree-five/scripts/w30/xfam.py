# S1 test: X-families (flip any set of interior chains of the pair {s,t}|{u,w}) of bad colourings that have at least one interior X-chain:
# is every colouring of the family locked?   usage: plantri -m5 -a N | python3 xfam.py
import sys, itertools
sys.path.insert(0,'/home/claude/w25')
from arcs import D5
from lib import canon
from collections import Counter
def comps(d,c,cols):
    seen=set(); out=[]
    for v in range(d.m):
        if v in seen or c[v] not in cols: continue
        K={v}; st=[v]
        while st:
            x=st.pop()
            for y in d.N[x]:
                if y not in K and c[y] in cols: K.add(y); st.append(y)
        seen|=K; out.append(K)
    return out
tot=Counter(); ex=[]
for line in sys.stdin:
    parts=line.split(); n=int(parts[0]); rots=parts[1].split(',')
    for v in range(n):
        if len(rots[v])!=5: continue
        d=D5(line,v); typ={c:d.typ(c) for c in d.cols}; done=set()
        for c in d.cols:
            if typ[c] not in ('A','B','C') or c in done: continue
            kind,j,sing,x=d.info(c); s=c[j]; t=c[(j+1)%5]
            inter=[K for K in comps(d,c,(s,t))+comps(d,c,tuple(set(range(4))-{s,t})) if not any(r in K for r in range(5))]
            k=len(inter)
            if k==0:
                done.add(c); tot['rigid_'+typ[c]]+=1; continue
            if k>14: tot['too big']+=1; done.add(c); continue
            fam=[]; types=Counter()
            for mask in range(1<<k):
                l=list(c)
                for i in range(k):
                    if mask>>i&1:
                        for u in inter[i]: l[u]^=x      # x = value of the X pair: s^t = u^w
                c2=canon(tuple(l)); fam.append(c2); types[typ[c2]]+=1
            done|=set(fam)
            tot['families']+=1
            if types['C']==len(fam):
                tot['ALL LOCKED families']+=1
                if len(ex)<5: ex.append((n,v,k,len(set(fam))))
            if types['C']>0 and types['A']==0 and types['B']>0: tot['families with C and B, no A']+=1
            tot['fam_size_%d'%min(k,6)]+=1
print(dict(tot)); print("examples of all-locked X-families (n, v, #interior chains, #colourings):",ex)
