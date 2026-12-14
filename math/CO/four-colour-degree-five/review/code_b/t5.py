from lib import *
import itertools
adj = plantri(12,['-m5'])[0]
D = Disc(tris_from_rot(adj),0)
base = D.colourings()
perms4 = list(itertools.permutations(range(4)))
def canonV(cd):
    t = cd[D.order[0]]
    return tuple(cd[u]^t for u in D.order)
allc = set()
for c in base:
    for p in perms4:
        allc.add(canonV({u:p[c[i]] for i,u in enumerate(D.order)}))
cols = sorted(allc); idx={c:i for i,c in enumerate(cols)}; N=len(cols)
cds=[{u:c[i] for i,u in enumerate(D.order)} for c in cols]
def fwd(cd):
    k,u = D.classify(cd); return (u+1)%5 if k=='B' else u
sig=[idx[canonV(D.move(cd,fwd(cd)))] for cd in cds]
om=[idx[canonV(D.omega(cd))] for cd in cds]
so=[sig[om[i]] for i in range(N)]
# group orbits
par=list(range(N))
def f(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
for i in range(N):
    par[f(i)]=f(sig[i]); par[f(i)]=f(om[i])
from collections import defaultdict
orb=defaultdict(list)
for i in range(N): orb[f(i)].append(i)
def cyc(perm, S):
    seen=set(); n=0
    for i in S:
        if i in seen: continue
        n+=1
        while i not in seen: seen.add(i); i=perm[i]
    return n
print('N mod V4',N,'group orbits',len(orb))
for r,S in orb.items():
    chi=cyc(sig,S)+cyc(om,S)+cyc(so,S)-len(S)
    print(' orbit size',len(S),'cycles',cyc(sig,S),cyc(om,S),cyc(so,S),'chi',chi,'genus',(2-chi)/2, 'omega fixed', sum(om[i]==i for i in S))
