import sys, t1
from lib import *
# towers and min-degree-5 graphs
for k in (2,3):
    tris = tower(k)
    t1.stats.clear(); t1.EXTRA = (k==3)
    r = t1.analyse(tris, 0)
    print('tower', k, 'pole', {a:b for a,b in t1.stats.items()})
    D, cols, cds, cls, ct, nbr, sig, ty, tau, S = r
    from collections import Counter
    print(Counter(ct))
t1.EXTRA=False
tris = tower(3)
for v in (1,):
    t1.stats.clear()
    r = t1.analyse(tris, v)
    print('tower 3 vertex', v, {a:b for a,b in t1.stats.items() if not a.startswith('dS')})
    print(Counter(r[4]))
for n in (12,14,15,16,17):
    t1.stats.clear()
    for adj in plantri(n, ['-m5']):
        tris = tris_from_rot(adj)
        for v in range(n):
            if len(adj[v]) == 5:
                t1.analyse(tris, v)
    print(n, {a:b for a,b in t1.stats.items() if not a.startswith('rel')})
print(dict(t1.bad_examples))
