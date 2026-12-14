#!/usr/bin/env python3
"""Check of the signed identities at a vertex v of degree 5 (reads plantri -a from stdin).
tau(c) = Jacobi symbol (2 / S(c)),  S = Heawood sum over the inner triangles of D = T - v.
Claims:  (1) S is odd;  (2) B^tau + 2 C^tau = 0;  (3) 2 A^tau + B^tau = 2 G0^tau + G1^tau.
Types: bad A/B/C = 2/1/0 free moves, good G0/G1/G2 = number of jumps."""
import sys
from itertools import permutations
PSIGN = {}
for p in permutations(range(4)):
    s = 1
    for i in range(4):
        for j in range(i + 1, 4):
            if p[i] > p[j]: s = -s
    PSIGN[p] = s
def parse(line):
    n, rest = line.split(None, 1)
    return int(n), [[ord(ch) - 97 for ch in part] for part in rest.strip().split(',')]
def faces(n, adj):
    F = set()
    for u in range(n):
        d = len(adj[u])
        for i in range(d):
            t = (u, adj[u][i], adj[u][(i + 1) % d])
            k = t.index(min(t)); F.add(t[k:] + t[:k])
    return F
def connected(adj, alive, col, a, b, pair):
    if col[a] not in pair or col[b] not in pair: return False
    seen = {a}; st = [a]
    while st:
        x = st.pop()
        if x == b: return True
        for y in adj[x]:
            if alive[y] and y not in seen and col[y] in pair: seen.add(y); st.append(y)
    return False
def run(n, adj, v, stats):
    ring = adj[v]; alive = [True] * n; alive[v] = False
    inner = [f for f in faces(n, adj) if v not in f]
    f0 = inner[0]; col = [-1] * n
    col[f0[0]], col[f0[1]], col[f0[2]] = 0, 1, 2
    placed = set(f0); rem = set(range(n)) - placed - {v}; seq = []
    while rem:
        u = max(rem, key=lambda x: sum(1 for w in adj[x] if w in placed)); seq.append(u); placed.add(u); rem.discard(u)
    tot = dict(A=0, B=0, C=0, G0=0, G1=0, G2=0); cnt = dict(tot)
    def leaf():
        S = 0
        for (a, b, c) in inner:
            m = 6 - col[a] - col[b] - col[c]
            S += PSIGN[(col[a], col[b], col[c], m)]
        assert S % 2 == 1, "S even"
        tau = 1 if S % 8 in (1, 7) else -1
        rc = [col[x] for x in ring]
        if len(set(rc)) == 3:
            # ring pattern (a,b,a,b,c) up to rotation: find the single colour c at position k
            k = [i for i in range(5) if rc.count(rc[i]) == 1][0]
            r = [ring[(k + 1 + i) % 5] for i in range(5)]          # r[0..3] = a,b,a,b ; r[4] = c
            a_, b_, c_ = col[r[0]], col[r[1]], col[r[4]]; d_ = 6 - a_ - b_ - c_
            g = int(connected(adj, alive, col, r[1], r[3], (b_, d_))) + int(connected(adj, alive, col, r[0], r[2], (a_, d_)))
            key = "G%d" % g
        else:
            # ring (s,t,u,w,t): special vertex n_j has the colour s whose two ring neighbours are equal
            j = [i for i in range(5) if rc[(i + 1) % 5] == rc[(i + 4) % 5]][0]
            r = [ring[(j + i) % 5] for i in range(5)]
            s_, u_, w_ = col[r[0]], col[r[2]], col[r[3]]
            free = int(not connected(adj, alive, col, r[0], r[2], (s_, u_))) + int(not connected(adj, alive, col, r[0], r[3], (s_, w_)))
            key = "CBA"[free]
        tot[key] += tau; cnt[key] += 1
    def rec(i):
        if i == len(seq): leaf(); return
        u = seq[i]; used = 0
        for w in adj[u]:
            if alive[w] and col[w] >= 0: used |= 1 << col[w]
        for k in range(4):
            if not used >> k & 1:
                col[u] = k; rec(i + 1); col[u] = -1
    rec(0)
    ok2 = tot["B"] + 2 * tot["C"] == 0
    ok3 = 2 * tot["A"] + tot["B"] == 2 * tot["G0"] + tot["G1"]
    stats[0] += 1; stats[1] += ok2; stats[2] += ok3; stats[3] += cnt["C"]
    stats[4] += (cnt["A"] + cnt["B"] + cnt["C"] > 0 and tot["A"] + tot["B"] + tot["C"] == 0)
    if not (ok2 and ok3): print("VIOLATION", n, v, tot, cnt)
stats = [0, 0, 0, 0, 0]; nn = 0
for line in sys.stdin:
    line = line.strip()
    if not line: continue
    n, adj = parse(line); nn = n
    for v in range(n):
        if len(adj[v]) == 5: run(n, adj, v, stats)
print("n=%d: vertex cases %d | identity B+2C=0 holds in %d | identity 2A+B=2G0+G1 holds in %d | locked colourings seen %d | cases with signed bad sum 0: %d" % (nn, *stats))
