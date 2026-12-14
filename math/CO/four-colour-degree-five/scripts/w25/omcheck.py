# Check: omega (recolour the joining path gamma) = recolour along ALL closed curves of the X split at once (up to renaming colours),
# i.e. XOR x on every X-chain at odd distance from the two ring chains in the tree of X-chains.
import sys
from arcs import *
from collections import Counter, deque
def xchains(d,c,x):
    comp=[-1]*d.m; k=0
    for s0 in range(d.m):
        if comp[s0]>=0: continue
        comp[s0]=k; st=[s0]
        while st:
            u=st.pop()
            for w in d.N[u]:
                if comp[w]<0 and (c[w]==c[u] or c[w]==c[u]^x): comp[w]=k; st.append(w)
        k+=1
    return comp,k
def alt(d,c):
    kind,j,sing,x=d.info(c); comp,k=xchains(d,c,x)
    adj=[set() for _ in range(k)]
    for u in range(d.m):
        for w in d.N[u]:
            if comp[u]!=comp[w]: adj[comp[u]].add(comp[w])
    depth=[-1]*k; dq=deque()
    for r in {comp[i] for i in range(5)}: depth[r]=0; dq.append(r)
    while dq:
        a=dq.popleft()
        for b in adj[a]:
            if depth[b]<0: depth[b]=depth[a]+1; dq.append(b)
    l=list(c)
    for u in range(d.m):
        if depth[comp[u]]%2==1: l[u]^=x
    return canon(tuple(l))
tot=Counter()
for ln in sys.stdin:
    ln=ln.strip()
    if not ln: continue
    rot=ln.split()[1].split(',')
    for v in range(len(rot)):
        if len(rot[v])!=5: continue
        d=D5(ln,v)
        for c in d.cols:
            tot['equal' if alt(d,c)==omega(d,c) else 'DIFFERENT']+=1
print(dict(tot))
