#!/usr/bin/env python3
"""Even and odd 4-colourings (Tutte 1969) of plane triangulations.
Reads plantri ASCII (-a) from stdin.  Colourings are counted up to permutation of colours
(one facial triangle is coloured 0,1,2).  Parity = parity of the sum of the degrees in one colour class
(the same for all four classes, Tutte).  Prints the triangulations with E = O > 0 and a summary."""
import sys
def parse(line):
    n, rest = line.split(None, 1) if ' ' in line else (line, '')
    adj = [[ord(ch) - 97 for ch in part] for part in rest.strip().split(',')]
    return int(n), adj
def count(n, adj):
    deg = [len(a) for a in adj]
    a, b = 0, adj[0][0]
    c = adj[0][1]                       # consecutive neighbours of 0 form a face with 0
    col = [-1] * n; col[a], col[b], col[c] = 0, 1, 2
    order = [v for v in range(n) if col[v] < 0]
    # order by number of already placed neighbours (greedy)
    placed = {a, b, c}; seq = []
    rem = set(order)
    while rem:
        v = max(rem, key=lambda u: sum(1 for w in adj[u] if w in placed))
        seq.append(v); placed.add(v); rem.discard(v)
    res = [0, 0]
    def rec(i):
        if i == len(seq):
            par = sum(deg[v] for v in range(n) if col[v] == 0) & 1
            # check Tutte: same parity for every non-empty class is automatic; use class 0
            res[par] += 1; return
        v = seq[i]; used = 0
        for w in adj[v]:
            if col[w] >= 0: used |= 1 << col[w]
        for k in range(4):
            if not used >> k & 1:
                col[v] = k; rec(i + 1); col[v] = -1
    rec(0)
    return res
tot = 0; bal = 0; both = 0; ex = []
for line in sys.stdin:
    line = line.strip()
    if not line: continue
    n, adj = parse(line); tot += 1
    E, O = count(n, adj)
    if E and O: both += 1
    if E == O and E > 0:
        bal += 1
        if len(ex) < 3: ex.append((line, E, O))
print("n=%d triangulations=%d  both parities present=%d  E=O>0: %d" % (n, tot, both, bal))
for e in ex: print("   example:", e)
