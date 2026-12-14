import sys
from lib import *
from collections import Counter, defaultdict
import itertools

stats = Counter()
ex = defaultdict(list)
def fail(key, info=None):
    stats['FAIL_' + key] += 1
    if len(ex[key]) < 2: ex[key].append(info)

PAIRS = [frozenset(p) for p in itertools.combinations(range(4), 2)]

def interior_chains(D, cd, pair):
    rs = set(D.ring)
    chs = D.chains(cd, pair)
    return [c for c in chs if not (c & rs)], [c for c in chs if c & rs]

def analyse(tris, v):
    D = Disc(tris, v)
    if D.d != 5: return
    stats['cases'] += 1
    cols = D.colourings()
    idx = {c: i for i, c in enumerate(cols)}
    N = len(cols)
    cds = [D.asdict(c) for c in cols]
    cls = [D.classify(cd) for cd in cds]
    rs = set(D.ring)
    nint = [{p: len(interior_chains(D, cd, p)[0]) for p in PAIRS} for cd in cds]
    nall = [{p: len(D.chains(cd, p)) for p in PAIRS} for cd in cds]
    m = D.m
    def I(i, k):
        return sum(nint[i][p] for p in PAIRS if k in p) - sum(nint[i][p] for p in PAIRS if k not in p)
    locked = [False] * N
    nfree = [0] * N
    info = [None] * N
    for i in range(N):
        cd = cds[i]
        k, u = cls[i]
        rc = D.ringcols(cd)
        # chain identity for each colour
        for c in range(4):
            Vk = [w for w in D.verts if cd[w] == c]
            p = sum(nall[i][pp] for pp in PAIRS if c in pp)
            q = sum(nint[i][pp] for pp in PAIRS if c not in pp)
            if p - q != 2 * len(Vk) + m - sum(D.deg[w] for w in Vk): fail('chain_identity')
        if k == 'B':
            j = u
            a, b, c, d = rc[j], rc[(j + 1) % 5], rc[(j + 2) % 5], rc[(j + 3) % 5]
            n = [D.ring[(j + t) % 5] for t in range(5)]
            Mac = D.chain(cd, n[0], {a, c}); Mad = D.chain(cd, n[0], {a, d})
            l1 = n[2] in Mac; l4 = n[3] in Mad
            nf = (not l1) + (not l4)
            nfree[i] = nf; locked[i] = (nf == 0)
            Va = [w for w in D.verts if cd[w] == a]
            if nf != 2 * len(Va) + m - 3 - sum(D.deg[w] for w in Va) - I(i, a): fail('freemove_bad')
            # partition identities
            def lhs(cl):
                A = [w for w in D.verts if cd[w] in cl]
                return 2 * len(A) - sum(D.deg[w] for w in A) + 2 * m
            xi = nint[i][frozenset((a, b))] - nint[i][frozenset((c, d))]
            eta = nint[i][frozenset((a, c))] - nint[i][frozenset((b, d))]
            zeta = nint[i][frozenset((a, d))] - nint[i][frozenset((b, c))]
            if lhs({a, b}) != 8 + 2 * xi: fail('partX')
            if lhs({a, c}) != 9 - 2 * l1 + 2 * eta: fail('partY')
            if lhs({a, d}) != 9 - 2 * l4 + 2 * zeta: fail('partZ')
            info[i] = (a, b, c, d, n, xi, eta, zeta)
            if locked[i]:
                # ring-meeting chain counts
                exp = {frozenset((a, b)): 1, frozenset((a, c)): 1, frozenset((a, d)): 1, frozenset((c, d)): 1, frozenset((b, c)): 2, frozenset((b, d)): 2}
                for pp in PAIRS:
                    if nall[i][pp] - nint[i][pp] != exp[pp]: fail('ringchains_locked')
                # parity of odd-degree vertices
                odd = lambda S: sum(1 for w in S if D.degT[w] % 2) % 2
                K1 = D.chain(cd, n[1], {b, d}); K4 = D.chain(cd, n[4], {b, c})
                if odd(K1) != 1 or odd(K4) != 1 or odd(Mac) != 1 or odd(Mad) != 1: fail('odd_parity_lockchains')
        else:
            a = rc[u]; b = rc[(u + 1) % 5]; c = rc[(u + 2) % 5]
            d = ({0, 1, 2, 3} - {a, b, c}).pop()
            n = [D.ring[(u + t) % 5] for t in range(5)]
            f1 = n[3] not in D.chain(cd, n[1], {b, d})
            f2 = n[4] not in D.chain(cd, n[2], {c, d})
            nf = f1 + f2
            Vd = [w for w in D.verts if cd[w] == d]
            if nf != 2 * len(Vd) + m - 3 - sum(D.deg[w] for w in Vd) - I(i, d): fail('freemove_good')
            # compare with particle classification
            x, parts, vals = D.particles(cd)
            for p in parts:
                new = D.move(cd, p)
                isfree = D.classify(new)[0] == 'B'
                if p == u and isfree != f1: fail('good_free_match1')
                if p == (u - 1) % 5 and isfree != f2: fail('good_free_match2')
        # interior chains: even number of odd-degree vertices
        for pp in PAIRS:
            for ch in interior_chains(D, cd, pp)[0]:
                if sum(1 for w in ch if D.degT[w] % 2) % 2: fail('interior_chain_parity')
    # ---- rotation: Kempe version vs particle version; deep-lock definitions; identities
    for i in range(N):
        if cls[i][0] != 'B': continue
        cd = cds[i]
        a, b, c, d, n, xi, eta, zeta = info[i]
        j = cls[i][1]
        x, parts, vals = D.particles(cd)
        p1, p4 = (j + 1) % 5, (j + 3) % 5
        new1, end1, cr1, tr1, reg1 = D.move(cd, p1, info=True)
        new4, end4, cr4, tr4, reg4 = D.move(cd, p4, info=True)
        K1 = D.chain(cd, n[1], {b, d}); K4 = D.chain(cd, n[4], {b, c})
        Mac = D.chain(cd, n[0], {a, c}); Mad = D.chain(cd, n[0], {a, d})
        l1 = n[2] in Mac; l4 = n[3] in Mad
        # particle move type agrees with Kempe locks
        t1 = D.classify(new1); t4 = D.classify(new4)
        if (t1[0] == 'B') != l1 or (t4[0] == 'B') != l4: fail('lock_vs_particle')
        if l1:
            if not (K1 <= reg1 and (reg1 & rs) == {n[1]}): fail('region_contains_K1')
            # region = K1 + enclosed interior chains
            k1 = dict(cd)
            for w in K1: k1[w] = b if cd[w] == d else d
            ik = idx[D.canon(k1)]; ip = idx[D.canon(new1)]
            if ik != ip: stats['kempe_rot_differs_from_particle_rot'] += 1
            # Kempe version: I(c) up by one, I(a) down by one when both locked
            if locked[i] and locked[ik]:
                stats['locked_locked_kempe'] += 1
                ni2 = {p: len(interior_chains(D, k1, p)[0]) for p in PAIRS}
                I2 = lambda k: sum(ni2[p] for p in PAIRS if k in p) - sum(ni2[p] for p in PAIRS if k not in p)
                if I2(c) != I(i, c) + 1 or I2(a) != I(i, a) - 1: fail('I_step')
                if sum(nint[i].values()) == 0 and sum(nint[ik].values()) == 0: fail('both_no_interior')
                a2, b2, c2, d2, n2, xi2, eta2, zeta2 = info[ik]
                if xi + xi2 + zeta + eta2 != 1: fail('halfchain_kempe')
                if zeta2 != eta: fail('zeta_eta_kempe')
            if locked[i] and locked[ip]:
                stats['locked_locked_particle'] += 1
                a2, b2, c2, d2, n2, xi2, eta2, zeta2 = info[ip]
                enc = reg1 - K1
                Na = sum(2 - D.deg[w] for w in enc if cd[w] == a); Nc = sum(2 - D.deg[w] for w in enc if cd[w] == c)
                val = xi + xi2 + zeta + eta2
                if val != 1 + Na - Nc: fail('halfchain_particle_corr', (val, Na, Nc))
                if val != 1: stats['halfchain_particle_not1'] += 1
                if not enc and val != 1: fail('halfchain_particle_noenc')
                if zeta2 != eta: fail('zeta_eta_particle')
                if len(reg1) == 1: fail('region_single_locked_locked')
                if sum(nint[i].values()) == 0 and sum(nint[ip].values()) == 0: fail('both_no_interior_particle')
                # lock chains cross inside region
                cdp = None
            if locked[i]:
                if locked[ik] != locked[ip]: stats['lockedness_differs_kempe_vs_particle'] += 1
        if locked[i]:
            stats['locked'] += 1
            # deep lock: Kempe-chain definition vs particle definition
            k1 = dict(cd)
            for w in K1: k1[w] = b if cd[w] == d else d
            k4 = dict(cd)
            for w in K4: k4[w] = b if cd[w] == c else c
            deepK = locked[idx[D.canon(k1)]] and locked[idx[D.canon(k4)]]
            deepP = locked[idx[D.canon(new1)]] and locked[idx[D.canon(new4)]]
            stats['deepK'] += deepK; stats['deepP'] += deepP
            if deepK != deepP: stats['deep_defs_differ'] += 1
            # double swap
            common = set(cr1) & set(cr4)
            touch = bool(K1 & K4) or any(w2 in K4 for w in K1 for w2 in D.nb[w])
            if (len(common) == 0) != (not touch): fail('repairable_equiv')
            # double move result proper exactly off common edges
            dbl = dict(cd)
            s1 = vals[p1]; s4 = vals[p4]
            for w in reg1: dbl[w] ^= (x ^ s1)
            for w in reg4: dbl[w] ^= (x ^ s4)
            mono = {frozenset(e) for e in D.edges if dbl[e[0]] == dbl[e[1]]}
            if mono != common: fail('double_swap_mono')
            # fan orbit: sigma^2 == sigma^-2
            def step(cdd, fw):
                kk, uu = D.classify(cdd)
                if kk == 'B': p = (uu + 1) % 5 if fw else (uu + 3) % 5
                else: p = uu if fw else (uu - 1) % 5
                return D.move(cdd, p)
            f2 = D.canon(step(step(cd, True), True)); b2 = D.canon(step(step(cd, False), False))
            if (f2 == b2) != (len(common) == 0): fail('fan_equiv')
            # crossing parity at common edges: even number of crossings
            ncross = 0
            for e in common:
                t = D.etri[e]
                opp = [w for ti in t for w in D.tris[ti] if w not in e]
                if cd[opp[0]] != cd[opp[1]]: ncross += 1
            if ncross % 2: fail('crossing_even')
            # 'two colours around ring vertex' not possible for both locked etc. skip
        # omega
        om, crj, trj, regj = D.omega(cd, info=True)
        if D.classify(om) != cls[i]: fail('omega_class')
        io = idx[D.canon(om)]
        om2 = D.omega(cds[io])
        if idx[D.canon(om2)] != i: fail('omega_involution')
        if (io == i) != (len(trj) == len(D.tris)): fail('omega_fixed_iff_all_triangles')
    # total crossings between curve systems x-y and x-z : interior x-edges with different opposite colours
    groups = defaultdict(set)
    for i in range(N):
        cd = cds[i]
        x, parts, vals = D.particles(cd)
        nc = 0
        for e, tl in D.etri.items():
            if len(tl) == 2 and D.val(cd, e) == x:
                opp = [w for ti in tl for w in D.tris[ti] if w not in e]
                if cd[opp[0]] != cd[opp[1]]: nc += 1
        # boundary data: colours of the ring and of the third vertices of the ring triangles
        key = (cls[i], tuple(D.ringcols(cd)), tuple(trisign(*[cd[w] for w in D.tris[D.etri[e][0]]]) for e in D.ringedge))
        groups[key].add(nc)
    for key, s in groups.items():
        stats['crossgroups'] += 1
        if len(s) > 1:
            stats['crossgroups_nonconstant'] += 1
            if len({z % 2 for z in s}) > 1: stats['crossgroups_parity_nonconstant'] += 1

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    for a in args:
        if a.startswith('m'):
            n = int(a[1:]); gs = plantri(n, ['-m5'])
        elif a.startswith('t'):
            gs = None; n = int(a[1:])
        else:
            n = int(a); gs = plantri(n)
        if gs is None:
            analyse(tower(n), 0)
        else:
            for adj in gs:
                tris = tris_from_rot(adj)
                for v in range(n):
                    if len(adj[v]) == 5: analyse(tris, v)
        print(a, dict(stats)); sys.stdout.flush()
        if '--per' in sys.argv: stats.clear()
    print(dict(ex))
