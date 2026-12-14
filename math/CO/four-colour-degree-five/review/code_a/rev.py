#!/usr/bin/env python3
# Independent referee check. Usage: plantri -a N | python3 rev.py [flags]
import sys
from collections import defaultdict, Counter

def parse(line):
    n, rest = line.split()
    n = int(n)
    adj = [[ord(ch) - 97 for ch in part] for part in rest.split(',')]
    return n, adj

def canon(col, order):
    m = {}
    out = [None] * len(col)
    for u in order:
        c = col[u]
        if c is None:
            continue
        if c not in m:
            m[c] = len(m)
    return tuple(None if c is None else m[c] for c in col)

class Case:
    def __init__(self, n, adj, v):
        self.n = n; self.adj = adj; self.v = v
        self.ring = adj[v][:]                    # cyclic order
        self.deg = [len(a) for a in adj]
        self.verts = [u for u in range(n) if u != v]
        # order: ring first then BFS
        order = self.ring[:]
        seen = set(order) | {v}
        i = 0
        while i < len(order):
            for w in adj[order[i]]:
                if w not in seen:
                    seen.add(w); order.append(w)
            i += 1
        self.order = order
        self.dadj = [[w for w in adj[u] if w != v] for u in range(n)]
        # faces of D: triangles (u, adj[u][i], adj[u][i+1]) not containing v
        tris = set()
        for u in range(n):
            a = adj[u]
            for i in range(len(a)):
                t = frozenset((u, a[i], a[(i + 1) % len(a)]))
                if v not in t:
                    tris.add(t)
        self.tris = list(tris)
        self.edge_tris = defaultdict(list)
        for ti, t in enumerate(self.tris):
            t = sorted(t)
            for e in ((t[0], t[1]), (t[0], t[2]), (t[1], t[2])):
                self.edge_tris[e].append(ti)
        self.cols = None

    def colourings(self):
        order = self.order; dadj = self.dadj
        pos = {u: i for i, u in enumerate(order)}
        prev = [[w for w in dadj[u] if pos[w] < pos[u]] for u in order]
        res = []
        col = [None] * self.n
        def rec(i, mx):
            if i == len(order):
                res.append(tuple(col)); return
            u = order[i]
            used = {col[w] for w in prev[i]}
            for c in range(min(mx + 1, 3) + 1):
                if c not in used:
                    col[u] = c
                    rec(i + 1, max(mx, c))
            col[u] = None
        rec(0, -1)
        return res

    def chain(self, col, u, c2):
        c1 = col[u]
        S = {u}; st = [u]
        while st:
            x = st.pop()
            for w in self.dadj[x]:
                if w not in S and (col[w] == c1 or col[w] == c2):
                    S.add(w); st.append(w)
        return S

    def swap(self, col, S, c1, c2):
        col = list(col)
        for u in S:
            col[u] = c2 if col[u] == c1 else c1
        return canon(col, self.order)

    def classify(self, col):
        r = self.ring
        rc = [col[u] for u in r]
        k = len(set(rc))
        if k == 3:
            cnt = Counter(rc)
            u = [i for i in range(5) if cnt[rc[i]] == 1][0]
            return ('G', u)
        else:
            j = [i for i in range(5) if rc[(i + 1) % 5] == rc[(i + 4) % 5]][0]
            return ('B', j)

def tri_edge(t):
    t = sorted(t)
    return [(t[0], t[1]), (t[0], t[2]), (t[1], t[2])]

def ek(u, w):
    return (u, w) if u < w else (w, u)

def walk_move(case, col, start_edge_idx, vals_cross, addval):
    """dual walk starting at ring edge start_edge_idx, crossing alternately edges; vals_cross: set of the two
    edge values that the curve crosses. Returns (new colouring canon, end ring edge idx, crossed edges list)"""
    r = case.ring
    ring_edges = {ek(r[i], r[(i + 1) % 5]): i for i in range(5)}
    e = ek(r[start_edge_idx], r[(start_edge_idx + 1) % 5])
    crossed = [e]
    ti = case.edge_tris[e]
    # ring edge belongs to exactly one triangle of D unless chord-degenerate
    assert len(ti) == 1, "ring edge in !=1 triangle"
    t = ti[0]
    cur_e = e
    ntri = 0
    while True:
        ntri += 1
        nxt = None
        for f in tri_edge(case.tris[t]):
            if f != cur_e and (col[f[0]] ^ col[f[1]]) in vals_cross:
                assert nxt is None
                nxt = f
        assert nxt is not None
        crossed.append(nxt)
        tl = [x for x in case.edge_tris[nxt] if x != t]
        if not tl:
            assert nxt in ring_edges
            end = ring_edges[nxt]
            break
        t = tl[0]; cur_e = nxt
    cs = set(crossed)
    # side: flood from r[start_edge_idx+1]... choose the endpoint; either side equivalent up to renaming
    s0 = r[(start_edge_idx + 1) % 5]
    S = {s0}; st = [s0]
    while st:
        x = st.pop()
        for w in case.dadj[x]:
            if w not in S and ek(x, w) not in cs:
                S.add(w); st.append(w)
    new = list(col)
    for u in S:
        new[u] ^= addval
    # check proper
    for u in case.verts:
        for w in case.dadj[u]:
            assert new[u] != new[w]
    return canon(new, case.order), end, crossed, ntri

def analyse(case, stats, verbose=False):
    cols = case.colourings()
    idx = {c: i for i, c in enumerate(cols)}
    r = case.ring
    N = len(cols)
    info = [None] * N
    A = B = C = 0; G = [0, 0, 0]
    Pcl = [0] * 5; Bcl = [0] * 5
    rot_plus = {}   # rotation rho: defined when chain to j+2 exists
    lockedset = set()
    kind = [None] * N
    rep = set()
    g0apart = 0
    Bplus = Bminus = 0
    for i, col in enumerate(cols):
        typ, j = case.classify(col)
        rc = [col[u] for u in r]
        if typ == 'B':
            Bcl[j] += 1
            n0, n1, n2, n3, n4 = [r[(j + k) % 5] for k in range(5)]
            a, b, c, d = col[n0], col[n1], col[n2], col[n3]
            ac = n2 in case.chain(col, n0, c)
            ad = n3 in case.chain(col, n0, d)
            # hex lemma cross-check
            bd13 = n3 in case.chain(col, n1, d)
            bc42 = n2 in case.chain(col, n4, c)
            assert ac != bd13 and ad != bc42
            nfree = (not ac) + (not ad)
            kind[i] = 'ABC'[2 - nfree]
            if nfree == 2: A += 1
            elif nfree == 1:
                B += 1
                if ac: Bplus += 1
                else: Bminus += 1
            else:
                C += 1; lockedset.add(i)
            if ac:
                K1 = case.chain(col, n1, d)
                assert K1 & set(r) == {n1}
                new = case.swap(col, K1, b, d)
                rot_plus[i] = idx[new]
            if ac and ad:
                K1 = case.chain(col, n1, d); K4 = case.chain(col, n4, c)
                apart = not (K1 & K4) and not any(w in K4 for u in K1 for w in case.dadj[u])
                if apart: rep.add(i)
        else:
            Pcl[j] += 1
            n0, n1, n2, n3, n4 = [r[(j + k) % 5] for k in range(5)]
            # ring (a, p, q, p, q), missing m
            m = ({0, 1, 2, 3} - set(rc)).pop()
            j1 = n3 in case.chain(col, n1, m)
            j2 = n2 in case.chain(col, n4, m)
            k = j1 + j2
            G[k] += 1
            kind[i] = 'G%d' % k
            L1 = case.chain(col, n1, m); L4 = case.chain(col, n4, m)
            apart = not (L1 & L4) and not any(w in L4 for u in L1 for w in case.dadj[u])
            info[i] = apart
            if k == 0 and apart: g0apart += 1
    # rotation structure
    rot_minus = {w: u for u, w in rot_plus.items()}
    assert len(rot_minus) == len(rot_plus)
    for u, w in rot_plus.items():
        assert kind[w] in 'BC'
    deep = set(); iso = 0; one = 0
    for i in lockedset:
        a1 = rot_plus[i] in lockedset; a2 = rot_minus[i] in lockedset
        if a1 and a2: deep.add(i)
        if i in rep:
            assert not a1 and not a2, "repairable but not isolated"
        else:
            if not a1 and not a2: iso += 1
            elif a1 != a2: one += 1
    Ck = len(rep); Ce = C - Ck; Cd = len(deep)
    G0p = G[0] - g0apart
    good = sum(G); bad = A + B + C
    assert good == sum(Pcl) and bad == sum(Bcl)
    assert 2 * A + B == 2 * G[0] + G[1], "identity"
    assert Bplus == Bminus
    assert Ck == g0apart, ("bijection", Ck, g0apart)
    assert 2 * iso + one <= 2 * G0p + G[1], "lemma"
    assert C - Cd <= B, "C-Cd<=B"
    assert C - Cd <= 2 * A + B
    vals = [Pcl[j] + Pcl[(j + 2) % 5] + Pcl[(j + 3) % 5] - Bcl[j] for j in range(5)]
    assert len(set(vals)) == 1 and 5 * vals[0] == 3 * good - bad, ("Pj identity", vals, good, bad)
    stats['cases'] += 1
    stats['cols'] += N
    if bad > 3 * good: stats['quarter_fail'] += 1
    if bad == 3 * good: stats['quarter_tight'] += 1
    if 2 * C > bad: stats['C_gt_half'] += 1
    if 2 * C > 3 * B: stats['J_fail'] += 1
    if 6 * C > 12 * A + 3 * B + 4 * G[1]: stats['F_fail'] += 1
    if 2 * Cd > 2 * A + B: stats['D_fail'] += 1
    if 2 * Cd > 2 * A + 2 * Ck + G[1]: stats['D2_fail'] += 1
    if Ce > 0:
        stats['Ce_pos'] += 1
        stats.setdefault('Ce_min_n', (case.n, min(case.deg)))
        if min(case.deg) >= 4: stats.setdefault('Ce_min_n_deg4', case.n)
    stats['Cd_total'] += Cd
    if Cd > 0:
        stats['cases_with_deep'] += 1
        stats['slots_in_deep_cases'] += 2 * G[0] + G[1]
    res = dict(A=A, B=B, C=C, G=tuple(G), Ck=Ck, Ce=Ce, Cd=Cd, G0p=G0p, iso=iso, one=one, good=good, bad=bad)
    # rotation cycles / chains
    if verbose:
        seen = set(); cyc = []
        for i in lockedset:
            if i in seen: continue
            # follow
            path = [i]; x = i; closed = False
            while True:
                x = rot_plus[x]
                if x == i: closed = True; break
                if x not in lockedset: break
                path.append(x)
            if closed:
                for y in path: seen.add(y)
                cyc.append(len(path))
        res['rot_cycles'] = cyc
    if PARTICLES:
        particles(case, cols, idx, kind, res, stats, verbose, deep, lockedset)
    return res

def particles(case, cols, idx, kind, res, stats, verbose, deep, lockedset):
    r = case.ring
    N = len(cols)
    mv = [None] * N        # for each colouring: dict particle edge -> (target, end edge, ntri)
    part = [None] * N
    typ = [None] * N
    for i, col in enumerate(cols):
        ev = [col[r[k]] ^ col[r[(k + 1) % 5]] for k in range(5)]
        cnt = Counter(ev)
        x = [val for val, c in cnt.items() if c == 3]
        assert len(x) == 1 and len(cnt) == 3
        x = x[0]
        ps = [k for k in range(5) if ev[k] != x]
        part[i] = tuple(ps)
        d = {}
        for p in ps:
            s = ev[p]; t = x ^ s
            new, end, crossed, ntri = walk_move(case, col, p, {x, s}, t)
            assert ntri % 2 == 1
            assert end != p and ev[end] == x
            d[p] = (idx[new], end)
        mv[i] = d
        # type
        cl, j = case.classify(col)
        if cl == 'B':
            m = col[r[j]]
        else:
            m = ({0, 1, 2, 3} - {col[u] for u in r}).pop()
        o = [0] * 4
        for u in case.verts:
            if case.deg[u] % 2: o[col[u]] ^= 1
        assert all(o[k] == o[m] ^ 1 for k in range(4) if k != m), "type relation"
        typ[i] = o[m]
    def mkind(i, j):
        a = kind[i][0] == 'G'; b = kind[j][0] == 'G'
        return 'J' if (a and b) else ('R' if (not a and not b) else 'F')
    # checks on moves
    for i in range(N):
        ps = part[i]
        (t1, e1), (t2, e2) = mv[i][ps[0]], mv[i][ps[1]]
        assert t1 != t2 and t1 != i and t2 != i
        nfree = sum(1 for t in (t1, t2) if mkind(i, t) == 'F')
        nj = sum(1 for t in (t1, t2) if mkind(i, t) == 'J')
        if kind[i][0] == 'G':
            assert kind[i] == 'G%d' % nj, (kind[i], nj)
        else:
            assert kind[i] == 'ABC'[2 - nfree]
        for p in ps:
            t, e = mv[i][p]
            # involution
            assert mv[t][e][0] == i and mv[t][e][1] == p, "not involution"
            k = mkind(i, t)
            if k == 'R': assert typ[t] != typ[i], "type thm R"
            else: assert typ[t] == typ[i], "type thm F/J"
            dd = (e - p) % 5
            if k == 'J': assert dd in (2, 3)
            else: assert dd in (1, 4)
    # orbits
    seen = [False] * N
    orbs = []
    for i0 in range(N):
        if seen[i0]: continue
        orb = [i0]; seen[i0] = True
        # go forward using particle ps[0] first
        prev = i0
        p = part[i0][0]
        cur, arr = mv[i0][p]
        moves = [(i0, p, cur, arr)]
        while cur != i0:
            seen[cur] = True; orb.append(cur)
            q = [z for z in part[cur] if z != arr][0]
            nxt, arr2 = mv[cur][q]
            moves.append((cur, q, nxt, arr2))
            cur, arr = nxt, arr2
        # closing consistency: the last arrival edge must be the other particle of i0
        assert arr != p
        F = R = J = 0; es = set(); disp = 0
        for (a, p_, b, e_) in moves:
            k = mkind(a, b)
            dd = (e_ - p_) % 5
            dd = dd if dd <= 2 else dd - 5
            if k == 'F': F += 1; es.add(dd)
            elif k == 'R': R += 1; es.add(-dd)
            else: J += 1; es.add(-dd // 2)
            disp += dd
        assert len(es) == 1, "direction lemma"
        sgn = es.pop()
        assert disp == sgn * (F - R - 2 * J)
        assert (F - R - 2 * J) % 5 == 0
        W = (F - R - 2 * J) // 5
        good = sum(1 for z in orb if kind[z][0] == 'G'); bad = len(orb) - good
        assert 5 * (W + J) == 3 * good - bad
        assert R % 2 == 0 and W % 2 == 0, ("parity", R, W)
        pat = ''.join(kind[z] if kind[z][0] == 'G' else kind[z] for z in orb)
        orbs.append((len(orb), good, bad, W, J, pat))
        if bad > 3 * good: stats['orbit_law_fail'] += 1
        if R == len(orb): stats['pure_rot_cycles'] += 1
        if len(orb) == 4:
            pass
    # repairable <-> orbit of four
    n4 = sum(1 for o in orbs if o[0] == 4 and o[1] == 1 and o[2] == 3)
    assert n4 == res['Ck'], ("fan orbits vs Ck", n4, res['Ck'])
    res['orbits'] = orbs
    # omega
    om = [None] * N
    for i, col in enumerate(cols):
        ev = [col[r[k]] ^ col[r[(k + 1) % 5]] for k in range(5)]
        x = [val for val, c in Counter(ev).items() if c == 3][0]
        ps = part[i]
        new, end, crossed, ntri = walk_move(case, col, ps[0], {ev[ps[0]], ev[ps[1]]}, x)
        assert end == ps[1]
        om[i] = idx[new]
        if om[i] == i:
            assert ntri == len(case.tris)
        else:
            assert ntri < len(case.tris)
        assert case.classify(cols[om[i]]) == case.classify(col)
    for i in range(N):
        assert om[om[i]] == i
    res['omega_fixed'] = sum(1 for i in range(N) if om[i] == i)
    # group <sigma, omega> orbits
    par = list(range(N))
    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    for i in range(N):
        for p in part[i]:
            a, b = find(i), find(mv[i][p][0])
            if a != b: par[a] = b
        a, b = find(i), find(om[i])
        if a != b: par[a] = b
    grp = defaultdict(lambda: [0, 0])
    for i in range(N):
        grp[find(i)][0 if kind[i][0] == 'G' else 1] += 1
    for g, b in grp.values():
        if b > 3 * g: stats['sigma_omega_fail'] += 1
    stats['sigma_omega_orbits'] += len(grp)
    res['om'] = om; res['mv'] = mv; res['part'] = part

PARTICLES = '--particles' in sys.argv
VERB = '--verbose' in sys.argv
ONLYDEG = 5

def main():
    stats = Counter()
    stats = defaultdict(int)
    for line in sys.stdin:
        line = line.strip()
        if not line or not line[0].isdigit(): continue
        n, adj = parse(line)
        for v in range(n):
            if len(adj[v]) != 5: continue
            case = Case(n, adj, v)
            res = analyse(case, stats, VERB)
            if VERB:
                o = res.pop('orbits', None); res.pop('om', None); res.pop('mv', None); res.pop('part', None)
                print(line.split()[0], 'v=%d' % v, 'mindeg=%d' % min(case.deg), res)
                if o is not None:
                    print('   orbits:', Counter((a, g, b, W, J, p if len(p) < 30 else p[:24] + '..') for a, g, b, W, J, p in o))
    print(dict(stats))

main()
