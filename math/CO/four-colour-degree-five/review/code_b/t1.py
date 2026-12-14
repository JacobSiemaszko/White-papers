import sys
from lib import *
from collections import Counter, defaultdict

stats = Counter()
EXTRA=False
bad_examples = defaultdict(list)

def fail(key, info=None):
    stats['FAIL_' + key] += 1
    if len(bad_examples[key]) < 3:
        bad_examples[key].append(info)

def analyse(tris, v, tag=''):
    D = Disc(tris, v)
    if D.d != 5:
        return
    stats['cases'] += 1
    cols = D.colourings()
    idx = {c: i for i, c in enumerate(cols)}
    N = len(cols)
    cds = [D.asdict(c) for c in cols]
    cls = [D.classify(cd) for cd in cds]
    assert all(k[0] in 'GB' for k in cls)
    parts = [D.particles(cd) for cd in cds]
    nbr = [dict() for _ in range(N)]   # particle edge -> (target idx, end edge, region info)
    reginfo = [dict() for _ in range(N)]
    for i in range(N):
        for p in parts[i][1]:
            new, end, crossed, trs, reg = D.move(cds[i], p, info=True)
            j = idx[D.canon(new)]
            nbr[i][p] = (j, end)
            stats['dSdirect_%s_%d' % ('F' if D.classify(new)[0]!=cls[i][0] else ('R' if cls[i][0]=='B' else 'J'), abs(D.heawood(new)-D.heawood(cds[i])))] += 1
            rr = [u for u in D.ring if u in reg]
            if len(rr) > 2:
                reg = set(D.verts) - reg
            reginfo[i][p] = (crossed, trs, reg)
    # involution
    for i in range(N):
        for p, (j, end) in nbr[i].items():
            if end not in nbr[j] or nbr[j][end][0] != i:
                fail('involution')
        a, b = [nbr[i][p][0] for p in nbr[i]]
        if a == b or a == i or b == i:
            fail('two_distinct')
    # sigma: forward particle
    def fwd(i):
        k, u = cls[i]
        return (u + 1) % 5 if k == 'B' else u
    sig = [nbr[i][fwd(i)][0] for i in range(N)]
    if sorted(sig) != list(range(N)):
        fail('sigma_perm')
    # displacement of forward move
    def kind(i, j):
        a, b = cls[i][0], cls[j][0]
        return 'F' if a != b else ('R' if a == 'B' else 'J')
    for i in range(N):
        p = fwd(i); j, end = nbr[i][p]
        d = (end - p) % 5
        kd = kind(i, j)
        exp = {'F': 1, 'R': 4, 'J': 3}[kd]
        if d != exp:
            fail('direction', (kd, d))
    # types of colourings
    def ctype(i):
        k = cls[i][0]
        nfree = sum(1 for p in nbr[i] if kind(i, nbr[i][p][0]) == 'F')
        return ('ABC'[2 - nfree] if False else {2: 'A', 1: 'B', 0: 'C'}[nfree]) if k == 'B' else {2: 'G0', 1: 'G1', 0: 'G2'}[nfree]
    ct = [ctype(i) for i in range(N)]
    # type parity
    def marked(i):
        rc = D.ringcols(cds[i])
        k, u = cls[i]
        if k == 'B':
            return rc[u]
        return ({0, 1, 2, 3} - set(rc)).pop()
    def typ(i):
        m = marked(i)
        return sum(1 for u in D.verts if cds[i][u] == m and D.degT[u] % 2 == 1) % 2
    ty = [typ(i) for i in range(N)]
    S = [D.heawood(cd) for cd in cds]
    tau = []
    for s in S:
        if s % 2 == 0:
            fail('S_even')
        tau.append(1 if (s % 8) in (1, 7) else -1)
    rel = set((ty[i], tau[i]) for i in range(N))
    if not (rel <= {(0, 1), (1, -1)} or rel <= {(0, -1), (1, 1)}):
        fail('tau_type_relation', rel)
    stats['rel_' + str(sorted(rel))] += 1
    for i in range(N):
        for p in nbr[i]:
            j = nbr[i][p][0]
            kd = kind(i, j)
            if (ty[i] != ty[j]) != (kd == 'R'):
                fail('type_theorem', kd)
            if (tau[i] != tau[j]) != (kd == 'R'):
                fail('tau_theorem', kd)
            # parity rule: region of the move
            crossed, trs, reg = reginfo[i][p]
            nodd = sum(1 for u in reg if D.degT[u] % 2 == 1)
            nring = sum(1 for u in D.ring if u in reg)
            if kd in 'FR':
                if nring != 1: fail('region_ring')
                if len(trs) % 2 != 1: fail('tri_parity')
                if nodd % 2 != 1: fail('parity_FR', kd)
            else:
                if len(trs) % 2 != 1: fail('tri_parity_J')
                # jump: the x-x path around the passed ring vertex
                x, pp, vals = parts[i]
                other = [q for q in pp if q != p][0]
                end = nbr[i][p][1]
                # ring vertex passed: n_m with edges not involving p, other, end
                rest = [e for e in range(5) if e not in (p, other, end)]
                assert len(rest) == 2 and (rest[1] - rest[0]) % 5 in (1, 4)
                e0 = rest[0] if (rest[1] - rest[0]) % 5 == 1 else rest[1]
                cr, tr2 = D.dualpath(cds[i], D.ringedge[e0], x, vals[p])
                if cr[-1] != D.ringedge[(e0 + 1) % 5]:
                    fail('jump_xx_path')
                rg = D.side(cr, D.ring[(e0 + 1) % 5])
                if sum(1 for u in D.ring if u in rg) != 1:
                    fail('jump_region')
                if sum(1 for u in rg if D.degT[u] % 2 == 1) % 2 != 0:
                    fail('parity_J')
                if len(tr2) % 2 != 0:
                    fail('tri_parity_xx')
    # orbits
    seen = [False] * N
    tot = Counter(ct)
    if 2 * tot['A'] + tot['B'] != 2 * tot['G0'] + tot['G1']:
        fail('kempe_count')
    sgn = Counter()
    for i in range(N):
        sgn[ct[i]] += tau[i]
    if sgn['B'] + 2 * sgn['C'] != 0: fail('signed1')
    if 2 * sgn['A'] + sgn['B'] != 2 * sgn['G0'] + sgn['G1']: fail('signed2')
    Qtot = 0
    for st in range(N):
        if seen[st]:
            continue
        orb = []
        i = st
        while not seen[i]:
            seen[i] = True; orb.append(i); i = sig[i]
        L = len(orb)
        stats['orbits'] += 1
        kinds = [kind(i, sig[i]) for i in orb]
        F, R, J = kinds.count('F'), kinds.count('R'), kinds.count('J')
        g = sum(1 for i in orb if cls[i][0] == 'G'); b = L - g
        if (F - R - 2 * J) % 5: fail('W_int')
        W = (F - R - 2 * J) // 5
        if (3 * g - b) != 5 * (W + J): fail('Q=W+J')
        Q = (3 * g - b) // 5
        Qtot += Q
        if R % 2: fail('R_even')
        if W % 2: fail('W_even', (L, F, R, J))
        if g == 0:
            stats['pure_rot_len_%d' % L] += 1
            if L % 10: fail('pure10')
        if Q < 0:
            stats['negQ_orbits'] += 1
        patt = ''.join(ct[i] for i in orb)
        if g==0 or (3*g-b)<0 or EXTRA: stats['orb_'+patt] += 1
        # signed per orbit
        so = Counter()
        for i in orb: so[ct[i]] += tau[i]
        if so['B'] + 2 * so['C'] != 0: fail('signed1_orbit')
        if 2 * so['A'] + so['B'] != 2 * so['G0'] + so['G1']: fail('signed2_orbit')
        # ring-vertex formulas
        gj = [0] * 5; Aj = [0] * 5; Cj = [0] * 5; Jk = [0] * 5; Rj = [0] * 5
        NCC = [0] * 5; NBB = [0] * 5
        for i in orb:
            k, u = cls[i]
            if k == 'G': gj[u] += 1
            elif ct[i] == 'A': Aj[u] += 1
            elif ct[i] == 'C': Cj[u] += 1
            j = sig[i]
            kd = kind(i, j)
            if kd == 'J':
                u2 = cls[j][1]
                # between P_k and P_{k+1}
                kk = u2 if (u - u2) % 5 == 1 else u
                if (u - u2) % 5 not in (1, 4): fail('jump_classes')
                Jk[kk] += 1
            if kd == 'R':
                u2 = cls[j][1]
                if (u2 - u) % 5 == 2:
                    lo, a, bb = u, i, j
                elif (u - u2) % 5 == 2:
                    lo, a, bb = u2, j, i
                else:
                    fail('rot_classes'); continue
                Rj[lo] += 1
                if ct[a] == 'C' and ct[bb] == 'C': NCC[lo] += 1
                if ct[a] == 'B' and ct[bb] == 'B': NBB[lo] += 1
        for j in range(5):
            if Q != gj[j] + Aj[j] - Cj[j] + Jk[(j + 1) % 5] + Jk[(j + 3) % 5]: fail('ringvertex1')
            if Q != gj[j] + gj[(j + 2) % 5] + Jk[(j + 3) % 5] - Rj[j]: fail('ringvertex2')
            if Q != Aj[j] + Aj[(j + 2) % 5] + NBB[j] - NCC[j] + Jk[j] + Jk[(j + 1) % 5] + Jk[(j + 3) % 5]: fail('cut')
        # runs: max locked run
    P = [0] * 5; B = [0] * 5
    for i in range(N):
        k, u = cls[i]
        (P if k == 'G' else B)[u] += 1
    for j in range(5):
        if P[j] + P[(j + 2) % 5] + P[(j + 3) % 5] - B[j] != Qtot: fail('one_class')
        if P[j] + B[(j - 1) % 5] != P[(j + 1) % 5] + B[(j + 2) % 5]: fail('circulation')
    return D, cols, cds, cls, ct, nbr, sig, ty, tau, S

if __name__ == '__main__':
    for n in map(int, sys.argv[1:]):
        for adj in plantri(n):
            tris = tris_from_rot(adj)
            for v in range(n):
                if len(adj[v]) == 5:
                    analyse(tris, v)
        print(n, dict(stats)); sys.stdout.flush()
    print(dict(bad_examples))
