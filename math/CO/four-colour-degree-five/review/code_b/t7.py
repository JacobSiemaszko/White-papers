import sys, itertools
from lib import *
from collections import Counter
# generic colourings of a sphere triangulation mod S4
def colourings_T(adj):
    n=len(adj); col=[-1]*n; res=[]
    def rec(i,mx):
        if i==n: res.append(tuple(col)); return
        for c in range(min(3,mx+1)+1):
            if all(col[w]!=c for w in adj[i] if w<i):
                col[i]=c; rec(i+1,max(mx,c))
        col[i]=-1
    rec(0,-1); return res
# degree 4 identity
st=Counter()
for n in range(6,11):
    for adj in plantri(n):
        for v in range(n):
            if len(adj[v])!=4: continue
            # colourings of T - v
            verts=[u for u in range(n) if u!=v]
            sub=[[w for w in adj[u] if w!=v] for u in range(n)]
            col={} ; X=Counter()
            order=verts
            def rec(i,mx):
                if i==len(order):
                    X[len({col[w] for w in adj[v]})]+=1; return
                u=order[i]
                for c in range(min(3,mx+1)+1):
                    if all(col.get(w,-1)!=c for w in sub[u]):
                        col[u]=c; rec(i+1,max(mx,c)); del col[u]
            rec(0,-1)
            st['deg4cases']+=1
            if X[3]!=X[4]+2*X[2]: st['FAIL_deg4']+=1
print(dict(st))
# mod 3 at 8 vertices
cnt=[len(colourings_T(adj)) for adj in plantri(8)]
print('n=8 counts mod S4:',cnt,'divisible by 3:',sum(c%3==0 for c in cnt))
# even/odd balance
for n in (9,10,11):
    bal=0; tot=0
    for adj in plantri(n):
        cs=colourings_T(adj); tot+=1
        ev=sum(1 for c in cs if sum(1 for u in range(n) if c[u]==0 and len(adj[u])%2)%2==0)
        if 2*ev==len(cs): bal+=1
    print('n',n,'triangulations',tot,'balanced even/odd',bal)
# band rule: extensions
res=Counter()
for m in itertools.product(range(4),repeat=5):
    if any(m[i]==m[(i+1)%5] for i in range(5)): continue
    k=len(set(m))
    ext=Counter()
    for nn in itertools.product(range(4),repeat=5):
        if any(nn[i]==nn[(i+1)%5] for i in range(5)): continue
        if any(nn[i] in (m[i],m[(i+1)%5]) for i in range(5)): continue
        ext[len(set(nn))]+=1
    res[(k,tuple(sorted(ext.items())))]+=1
print('band rule (colours on second ring, extensions by #ring colours):',dict(res))
