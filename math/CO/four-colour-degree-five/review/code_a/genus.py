exec(open('/tmp/review_a/extra.py').read())
import subprocess
line = subprocess.run(['/home/claude/bin_plantri','-a','-m5','12'],capture_output=True,text=True).stdout.strip().split('\n')[-1]
n, adj = parse(line)
case = Case(n, adj, 0); stats = defaultdict(int)
res = analyse(case, stats, False)
print({k: res[k] for k in ('A','B','C','G','good','bad','omega_fixed')}, [(o[0],o[1],o[2],o[3],o[4],o[5][:16]) for o in res['orbits']])
cols = case.colourings(); N = len(cols)
mv, part, om = res['mv'], res['part'], res['om']
# sigma: follow orbit forward
sig = [None]*N
i0 = 0; p = part[0][0]; cur = 0
while True:
    nxt, arr = mv[cur][p]
    sig[cur] = nxt
    p = [z for z in part[nxt] if z != arr][0]
    cur = nxt
    if cur == i0: break
assert None not in sig
ws = [om[sig[i]] for i in range(N)]; sw = [sig[om[i]] for i in range(N)]
for name, a, b, c in (('hypermap sigma,omega,omega*sigma', cycles(sig), cycles(om), cycles(ws)),):
    chi = a + b + c - N
    print(name, 'cycles', a, b, c, 'N', N, 'chi', chi, 'genus', (2-chi)/2)
# triangle gluing with three involutions: particle moves tau_a, tau_b need a consistent labelling; use the
# orbit parity (moves alternate along the single orbit): position parity along sigma
pos = {}; cur = 0; k = 0
while cur not in pos:
    pos[cur] = k; k += 1; cur = sig[cur]
t1 = [None]*N; t2 = [None]*N
siginv = [None]*N
for i in range(N): siginv[sig[i]] = i
for i in range(N):
    if pos[i] % 2 == 0: t1[i] = sig[i]; t2[i] = siginv[i]
    else: t1[i] = siginv[i]; t2[i] = sig[i]
for i in range(N): assert t1[t1[i]] == i and t2[t2[i]] == i
def comp(f, g): return [f[g[i]] for i in range(N)]
V = (cycles(comp(t1,t2)) + cycles(comp(t1,om)) + cycles(comp(t2,om)))
fixed = sum(1 for i in range(N) if om[i]==i)
print('three-involution model: cycles of pairwise products', cycles(comp(t1,t2)), cycles(comp(t1,om)), cycles(comp(t2,om)), 'omega fixed points', fixed)
