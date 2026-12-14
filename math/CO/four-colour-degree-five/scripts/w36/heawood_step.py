#!/usr/bin/env python3
"""Signed degree delta of bad colourings and its change under rotation steps (reads plantri -a).
For a bad colouring with ring (s,t,u,w,t) from n_j:  m = s^t, p = t^u, q = w^t (edge colours),
kappa = sign of (m,p,q);  delta = (eps*S*kappa + 1)/4 with one global sign eps (checked to be uniform)."""
import sys
from itertools import permutations
from collections import Counter
PSIGN = {}
for pm in permutations(range(4)):
    s = 1
    for i in range(4):
        for j in range(i + 1, 4):
            if pm[i] > pm[j]: s = -s
    PSIGN[pm] = s
S3 = {(1,2,3):1,(2,3,1):1,(3,1,2):1,(1,3,2):-1,(3,2,1):-1,(2,1,3):-1}
def parse(line):
    n, rest = line.split(None, 1)
    return int(n), [[ord(ch) - 97 for ch in part] for part in rest.strip().split(',')]
def faces(n, adj):
    F = set()
    for u in range(n):
        d = len(adj[u])
        for i in range(d):
            t = (u, adj[u][i], adj[u][(i + 1) % d]); k = t.index(min(t)); F.add(t[k:] + t[:k])
    return F
def chain(adj, alive, col, a, pair):
    seen = {a}; st = [a]
    while st:
        x = st.pop()
        for y in adj[x]:
            if alive[y] and y not in seen and col[y] in pair: seen.add(y); st.append(y)
    return seen
EPS = Counter(); HIST = Counter(); DEL = Counter(); NROT = [0]
def info(col, ring, inner):
    S = 0
    for (a, b, c) in inner:
        S += PSIGN[(col[a], col[b], col[c], 6 - col[a] - col[b] - col[c])]
    rc = [col[x] for x in ring]
    if len(set(rc)) != 4: return None
    j = [i for i in range(5) if rc[(i + 1) % 5] == rc[(i + 4) % 5]][0]
    s_, t_, u_, w_ = rc[j], rc[(j + 1) % 5], rc[(j + 2) % 5], rc[(j + 3) % 5]
    kappa = S3[(s_ ^ t_, t_ ^ u_, w_ ^ t_)]
    return j, S * kappa
def run(n, adj, v):
    ring = adj[v]; alive = [True] * n; alive[v] = False
    inner = [f for f in faces(n, adj) if v not in f]
    f0 = inner[0]; col = [-1] * n; col[f0[0]], col[f0[1]], col[f0[2]] = 0, 1, 2
    placed = set(f0); rem = set(range(n)) - placed - {v}; seq = []
    while rem:
        u = max(rem, key=lambda x: sum(1 for w in adj[x] if w in placed)); seq.append(u); placed.add(u); rem.discard(u)
    def leaf():
        r0 = info(col, ring, inner)
        if r0 is None: return
        j, sk = r0; EPS[sk % 4] += 1
        r = [ring[(j + i) % 5] for i in range(5)]
        s_, t_, u_, w_ = col[r[0]], col[r[1]], col[r[2]], col[r[3]]
        for kind, (a, b, pair, x, sw) in enumerate([(r[0], r[2], (s_, u_), r[1], (t_, w_)), (r[0], r[3], (s_, w_), r[4], (t_, u_))]):
            if b in chain(adj, alive, col, a, pair):            # locked on this side: rotation step = swap the chain at x
                ch = chain(adj, alive, col, x, sw); c2 = list(col)
                for y in ch: c2[y] = sw[0] + sw[1] - c2[y]
                j2, sk2 = info(c2, ring, inner)
                assert (j2 - j) % 5 == (2 if kind == 0 else 3)
                DEL[(kind, sk2 - sk)] += 1; NROT[0] += 1
        HIST[sk] += 1
    def rec(i):
        if i == len(seq): leaf(); return
        u = seq[i]; used = 0
        for w in adj[u]:
            if alive[w] and col[w] >= 0: used |= 1 << col[w]
        for k in range(4):
            if not used >> k & 1:
                col[u] = k; rec(i + 1); col[u] = -1
    rec(0)
nn = 0
for line in sys.stdin:
    line = line.strip()
    if not line: continue
    n, adj = parse(line); nn = n
    for v in range(n):
        if len(adj[v]) == 5: run(n, adj, v)
print("n=%d  S*kappa mod 4 over bad colourings: %s" % (nn, dict(EPS)))
print("   rotation steps: %d ; change of S*kappa by kind (0: j->j+2, 1: j->j+3): %s" % (NROT[0], dict(sorted(DEL.items()))))
print("   values of S*kappa over bad colourings: %s" % dict(sorted(HIST.items())))
