import sys, itertools, subprocess
from collections import defaultdict, deque

PLANTRI = '/home/claude/bin_plantri'

def plantri(n, opts=()):
    out = subprocess.run([PLANTRI, '-a', *opts, str(n)], capture_output=True, text=True).stdout
    res = []
    for line in out.split('\n'):
        line = line.strip()
        if not line or not line[0].isdigit():
            continue
        nn, rest = line.split()
        adj = [[ord(ch) - 97 for ch in part] for part in rest.split(',')]
        res.append(adj)
    return res

def tris_from_rot(adj):
    """oriented triangles from rotation system"""
    tris = set()
    for u in range(len(adj)):
        for k, v in enumerate(adj[u]):
            w = adj[u][(k + 1) % len(adj[u])]
            # triangle u,v,w (consistent orientation)
            t = (u, v, w)
            m = t.index(min(t))
            tris.add(t[m:] + t[:m])
    return sorted(tris)

def orient(tris):
    """orient a list of triangles (triples) consistently by propagation"""
    tris = [tuple(t) for t in tris]
    edge = defaultdict(list)
    for i, t in enumerate(tris):
        for k in range(3):
            edge[frozenset((t[k], t[(k + 1) % 3]))].append(i)
    done = {0}
    q = deque([0])
    while q:
        i = q.popleft()
        t = tris[i]
        for k in range(3):
            a, b = t[k], t[(k + 1) % 3]
            for j in edge[frozenset((a, b))]:
                if j in done:
                    continue
                s = tris[j]
                # s must traverse b->a
                idx = s.index(a)
                if s[(idx + 1) % 3] == b:
                    s = (s[0], s[2], s[1])
                tris[j] = s
                done.add(j)
                q.append(j)
    assert len(done) == len(tris)
    return tris

class Disc:
    def __init__(self, tris, v):
        """tris: oriented triangles of sphere triangulation T; v: removed vertex"""
        self.T = tris
        self.v = v
        self.degT = defaultdict(int)
        nb = defaultdict(set)
        for t in tris:
            for k in range(3):
                nb[t[k]].add(t[(k + 1) % 3]); nb[t[k]].add(t[(k + 2) % 3])
        self.nbT = nb
        for u in nb:
            self.degT[u] = len(nb[u])
        # ring in cyclic order
        nxt = {}
        for t in tris:
            if v in t:
                i = t.index(v)
                nxt[t[(i + 1) % 3]] = t[(i + 2) % 3]
        start = min(nxt)
        ring = [start]
        while nxt[ring[-1]] != start:
            ring.append(nxt[ring[-1]])
        self.ring = ring
        self.d = len(ring)
        self.tris = [t for t in tris if v not in t]
        self.verts = sorted(u for u in nb if u != v)
        self.m = len(self.verts)
        self.nb = {u: sorted(w for w in nb[u] if w != v) for u in self.verts}
        self.deg = {u: len(self.nb[u]) for u in self.verts}
        self.edges = sorted({tuple(sorted((a, b))) for u in self.verts for a, b in [(u, w) for w in self.nb[u]]})
        self.etri = defaultdict(list)
        for i, t in enumerate(self.tris):
            for k in range(3):
                self.etri[frozenset((t[k], t[(k + 1) % 3]))].append(i)
        self.ringedge = [frozenset((ring[i], ring[(i + 1) % self.d])) for i in range(self.d)]
        # vertex order for canonical form: BFS from ring[0]
        order = []
        seen = set()
        q = deque([ring[0]])
        seen.add(ring[0])
        while q:
            u = q.popleft(); order.append(u)
            for w in self.nb[u]:
                if w not in seen:
                    seen.add(w); q.append(w)
        assert len(order) == self.m
        self.order = order
        self.pos = {u: i for i, u in enumerate(order)}

    def canon(self, col):
        mp = {}
        out = [0] * self.m
        for i, u in enumerate(self.order):
            c = col[u] if isinstance(col, dict) else col[i]
            if c not in mp:
                mp[c] = len(mp)
            out[i] = mp[c]
        return tuple(out)

    def asdict(self, tup):
        return {u: tup[i] for i, u in enumerate(self.order)}

    def colourings(self, q=4, canonical=True):
        """all proper colourings (restricted growth => one per colour permutation class)"""
        res = []
        order = self.order
        prev = [[self.pos[w] for w in self.nb[u] if self.pos[w] < i] for i, u in enumerate(order)]
        col = [0] * self.m
        def rec(i, mx):
            if i == self.m:
                res.append(tuple(col)); return
            lim = min(q - 1, mx + 1) if canonical else q - 1
            for c in range(lim + 1):
                if all(col[j] != c for j in prev[i]):
                    col[i] = c
                    rec(i + 1, max(mx, c))
        rec(0, -1)
        return res

    # ---------- ring data
    def ringcols(self, cd):
        return [cd[u] for u in self.ring]

    def classify(self, cd):
        """returns ('G', u) or ('B', j) (d = 5, q = 4)"""
        rc = self.ringcols(cd)
        k = len(set(rc))
        if k == 3:
            for u in range(5):
                if rc.count(rc[u]) == 1:
                    return ('G', u)
        if k == 4:
            for j in range(5):
                if rc[(j + 1) % 5] == rc[(j + 4) % 5]:
                    return ('B', j)
        return ('S', None)

    def particles(self, cd):
        rc = self.ringcols(cd)
        vals = [rc[i] ^ rc[(i + 1) % 5] for i in range(5)]
        x = max(set(vals), key=vals.count)
        assert vals.count(x) == 3
        return x, [i for i in range(5) if vals[i] != x], vals

    def val(self, cd, e):
        a, b = tuple(e)
        return cd[a] ^ cd[b]

    def dualpath(self, cd, start_edge, v1, v2):
        """walk from ring edge start_edge crossing alternately edges of value v1 (start) , v2, v1...
        returns list of crossed edges (frozensets) incl. both ring edges, and list of triangles"""
        e = start_edge
        assert self.val(cd, e) == v1
        tri = self.etri[e][0]
        crossed = [e]
        trs = []
        want = v2
        while True:
            trs.append(tri)
            t = self.tris[tri]
            nxt = None
            for k in range(3):
                f = frozenset((t[k], t[(k + 1) % 3]))
                if f != e and self.val(cd, f) == want:
                    nxt = f
            assert nxt is not None
            crossed.append(nxt)
            others = [i for i in self.etri[nxt] if i != tri]
            if not others:
                break
            tri = others[0]
            e = nxt
            want = v1 if want == v2 else v2
        return crossed, trs

    def side(self, crossed, root):
        cs = set(crossed)
        seen = {root}
        q = deque([root])
        while q:
            u = q.popleft()
            for w in self.nb[u]:
                if w not in seen and frozenset((u, w)) not in cs:
                    seen.add(w); q.append(w)
        return seen

    def move(self, cd, i, info=False):
        """move the particle on ring edge i. returns new colouring dict (not canonical)"""
        x, parts, vals = self.particles(cd)
        assert i in parts
        s = vals[i]
        t = x ^ s
        crossed, trs = self.dualpath(cd, self.ringedge[i], s, x)
        end = self.ringedge.index(crossed[-1])
        # side: the one containing fewer ring vertices -> choose root = ring vertex strictly between
        root = self.ring[(i + 1) % 5]
        reg = self.side(crossed, root)
        if sum(1 for u in self.ring if u in reg) > 2:
            reg = set(self.verts) - reg
        new = dict(cd)
        for u in reg:
            new[u] ^= t
        if info:
            return new, end, crossed, trs, reg
        return new

    def omega(self, cd, info=False):
        x, parts, vals = self.particles(cd)
        i, k = parts
        crossed, trs = self.dualpath_yz(cd, self.ringedge[i], x)
        assert crossed[-1] == self.ringedge[k]
        reg = self.side(crossed, self.ring[(i + 1) % 5])
        new = dict(cd)
        for u in reg:
            new[u] ^= x
        if info:
            return new, crossed, trs, reg
        return new

    def dualpath_yz(self, cd, start_edge, x):
        e = start_edge
        tri = self.etri[e][0]
        crossed = [e]; trs = []
        while True:
            trs.append(tri)
            t = self.tris[tri]
            nxt = None
            for k in range(3):
                f = frozenset((t[k], t[(k + 1) % 3]))
                if f != e and self.val(cd, f) != x:
                    nxt = f
            crossed.append(nxt)
            others = [i for i in self.etri[nxt] if i != tri]
            if not others:
                break
            tri = others[0]; e = nxt
        return crossed, trs

    def chain(self, cd, u, pair):
        seen = {u}
        q = deque([u])
        while q:
            a = q.popleft()
            for w in self.nb[a]:
                if w not in seen and cd[w] in pair:
                    seen.add(w); q.append(w)
        return seen

    def chains(self, cd, pair):
        """list of chains (sets) of the colour pair"""
        res = []
        seen = set()
        for u in self.verts:
            if cd[u] in pair and u not in seen:
                ch = self.chain(cd, u, pair)
                seen |= ch
                res.append(ch)
        return res

    def heawood(self, cd):
        S = 0
        for t in self.tris:
            S += trisign(cd[t[0]], cd[t[1]], cd[t[2]])
        return S

def permsign(p):
    s = 1
    p = list(p)
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]:
                s = -s
    return s

def trisign(a, b, c):
    d = 6 - a - b - c
    return permsign((a, b, c, d))

def tower(k):
    """two poles and k rings of five; returns oriented triangles; pole N = 0"""
    def r(j, i):
        return 1 + 5 * j + (i % 5)
    S = 1 + 5 * k
    tris = []
    for i in range(5):
        tris.append((0, r(0, i), r(0, i + 1)))
        tris.append((S, r(k - 1, i), r(k - 1, i + 1)))
    for j in range(k - 1):
        for i in range(5):
            tris.append((r(j, i), r(j, i + 1), r(j + 1, i + 1)))
            tris.append((r(j, i), r(j + 1, i), r(j + 1, i + 1)))
    return orient(tris)
