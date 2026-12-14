#!/usr/bin/env python3
# q-colour identities, checked as exact polynomial identities. plantri -a N | python3 qlaw.py
import sys
from collections import defaultdict
import sympy as sp
q = sp.symbols('q')

def ff(k):
    r = sp.Integer(1)
    for i in range(k): r *= (q - i)
    return r

def parse(line):
    n, rest = line.split()
    return int(n), [[ord(ch) - 97 for ch in part] for part in rest.split(',')]

def partition_counts(n, adj, v, maxk=None):
    """a[(r,k)] = number of partitions of V(D) into k independent blocks, r of which meet the ring;
       also b[(pattern,k)] for ring pattern (restricted growth of ring)"""
    ring = adj[v]
    order = ring[:]
    seen = set(order) | {v}
    i = 0
    while i < len(order):
        for w in adj[order[i]]:
            if w not in seen: seen.add(w); order.append(w)
        i += 1
    pos = {u: i for i, u in enumerate(order)}
    prev = [[pos[w] for w in adj[u] if w != v and pos[w] < pos[u]] for u in order]
    d = len(ring)
    res = defaultdict(int)
    col = [0] * len(order)
    def rec(i, mx, pat):
        if i == d:
            pat = tuple(col[:d])
        if i == len(order):
            res[(pat, mx + 1)] += 1; return
        used = {col[w] for w in prev[i]}
        for c in range(mx + 2):
            if c not in used:
                col[i] = c
                rec(i + 1, max(mx, c), pat)
    rec(0, -1, None)
    return res, d

stats = defaultdict(int)
SHAREONLY = '--share' in sys.argv
for line in sys.stdin:
    line = line.strip()
    if not line or not line[0].isdigit(): continue
    n, adj = parse(line)
    for v in range(n):
        d = len(adj[v])
        if d < 4 or d > 7: continue
        res, d = partition_counts(n, adj, v)
        # N_r(q)
        N = defaultdict(lambda: sp.Integer(0))
        N4 = defaultdict(int)
        for (pat, k), cnt in res.items():
            r = len(set(pat))
            N[r] += cnt * ff(k)
            if k <= 4: N4[r] += cnt * [0, 4, 12, 24, 24][k]
        tot4 = sum(N4.values()); le3 = sum(c for r, c in N4.items() if r <= 3)
        PT4 = sum((4 - r) * c for r, c in N4.items())
        stats['cases_d%d' % d] += 1
        if le3 * 2 ** (d - 3) < tot4: stats['share_fail_d%d' % d] += 1
        if PT4 * 2 ** (d - 3) < tot4: stats['Pform_fail_d%d' % d] += 1
        if SHAREONLY: continue
        PD = sum(N.values()); PT = sum((q - r) * N[r] for r in N)
        L = sp.expand((q - 2) ** (d - 3) * PT - (q - 3) ** (d - 2) * PD)
        gold = q * q - 3 * q + 1
        quo, rem = sp.div(L, sp.expand(gold * q * (q - 1) * (q - 2)), q)
        if rem != 0: stats['golden_div_fail_d%d' % d] += 1
        else:
            K = sp.Poly(sp.expand(quo.subs(q, q + 4)), q)
            if any(c < 0 for c in K.all_coeffs()): stats['K_negcoef_d%d' % d] += 1
        if d == 4:
            if sp.expand(L - gold * N[2]) != 0: stats['d4_identity_fail'] += 1
        if d == 5:
            lhs = sp.expand(L * (q - 4)); rhs = sp.expand(gold * ((q - 4) * N[4] - 3 * N[5]))
            if lhs != rhs: stats['d5_identity_fail'] += 1
            FD, rem = sp.div(sp.expand((q - 4) * N[4] - 3 * N[5]), sp.expand(ff(5)), q)
            assert rem == 0
            c = sp.Poly(sp.expand(FD.subs(q, q + 4)), q).all_coeffs() if FD != 0 else [0]
            if any(x < 0 for x in c): stats['FD_negcoef'] += 1
            S4 = sp.cancel(N[5] / ff(5)).subs(q, 4)
            if S4 < 0: stats['S4_negative'] += 1
            # sign for 2.618<q<3
            val = FD.subs(q, sp.Rational(28, 10)) if FD != 0 else 0
            if val > 0: stats['FD_pos_at_2.8'] += 1
            if val < 0: stats['FD_neg_at_2.8'] += 1
            Lv = L.subs(q, sp.Rational(28, 10))
            if Lv < 0: stats['L5_neg_at_2.8'] += 1
            if Lv > 0: stats['L5_pos_at_2.8'] += 1
        if d == 6:
            lhs = sp.expand(L * (q - 2) * (q - 3) * (q - 4) * (q - 5))
            rhs = sp.expand(gold * (((q - 2) ** 3 + (q - 3) ** 2 * (q - 1)) * N[2] * (q - 2) * (q - 3) * (q - 4) * (q - 5)
                                    + (q - 2) ** 2 * (q - 3) ** 2 * ((q - 5) * N[5] - 6 * N[6])))
            if lhs != rhs: stats['d6_identity_fail'] += 1
            M = sp.cancel(N[5] / ff(5) - 6 * N[6] / ff(6))
            if M.subs(q, 4) < 0: stats['d6_M4_negative'] += 1
            for qq in (6, 7, 8):
                if M.subs(q, qq) < 0: stats['d6_M_neg_q>=6'] += 1
print(dict(stats))
