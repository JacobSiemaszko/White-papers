import sys, io
sys.argv = ['rev.py', '--particles']
src = open('/tmp/review_a/rev.py').read().replace("\nmain()\n", "\n")
exec(src)
from collections import defaultdict, Counter

def cycles(perm):
    seen = [False]*len(perm); c = 0
    for i in range(len(perm)):
        if not seen[i]:
            c += 1; j = i
            while not seen[j]: seen[j] = True; j = perm[j]
    return c

def kempe_classes(case, cols, idx):
    N = len(cols); par = list(range(N))
    def find(a):
        while par[a] != a:
            par[a] = par[par[a]]; a = par[a]
        return a
    nbr = [set() for _ in range(N)]
    for i, col in enumerate(cols):
        for c1 in range(4):
            for c2 in range(c1+1, 4):
                seen = set()
                for u in case.verts:
                    if col[u] in (c1, c2) and u not in seen:
                        S = case.chain(col, u, c1 if col[u] == c2 else c2)
                        seen |= S
                        j = idx[case.swap(col, S, c1, c2)]
                        nbr[i].add(j)
                        a, b = find(i), find(j)
                        if a != b: par[a] = b
    return [find(i) for i in range(N)], nbr

def run(lines, do_kempe=True, label=''):
    st = defaultdict(int); maxdist = 0
    for line in lines:
        line = line.strip()
        if not line or not line[0].isdigit(): continue
        n, adj = parse(line)
        for v in range(n):
            if len(adj[v]) != 5: continue
            case = Case(n, adj, v)
            stats = defaultdict(int)
            res = analyse(case, stats, False)
            cols = case.colourings(); idx = {c: i for i, c in enumerate(cols)}
            good = [case.classify(c)[0] == 'G' for c in cols]
            for (L, g, b, W, J, pat) in res['orbits']:
                if g > 0 and b > 3*g: st['orbit_law_fail_with_good'] += 1
                st['orbits'] += 1
            if do_kempe:
                cl, nbr = kempe_classes(case, cols, idx)
                cnt = defaultdict(lambda: [0, 0])
                for i in range(len(cols)): cnt[cl[i]][0 if good[i] else 1] += 1
                st['classes'] += len(cnt); st['cases'] += 1
                if len(cnt) > 1: st['multi_class_cases'] += 1
                if res['Cd'] > 0: st['deepcases'] += 1; st['deepcase_classes'] += len(cnt)
                for g, b in cnt.values():
                    if g == 0: st['locked_class'] += 1
                    if b > 3*g: st['class_law_fail'] += 1
                    if b == 3*g: st['class_tight'] += 1
                # distance to good
                dist = [0 if good[i] else None for i in range(len(cols))]
                fr = [i for i in range(len(cols)) if good[i]]; d = 0
                while fr:
                    d += 1; nf = []
                    for i in fr:
                        for j in nbr[i]:
                            if dist[j] is None: dist[j] = d; nf.append(j)
                    fr = nf
                m = max(x for x in dist if x is not None)
                st['maxdist_%d' % m] += 1
    print(label, dict(st))

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
