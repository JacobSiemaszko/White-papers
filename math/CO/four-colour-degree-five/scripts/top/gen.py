import random, itertools, sys, subprocess, math
from collections import defaultdict
from fractions import Fraction
seed=int(sys.argv[1]); random.seed(seed); N=int(sys.argv[2]); nmin,nmax=int(sys.argv[3]),int(sys.argv[4])
def adj(F):
    A=defaultdict(set)
    for f in F:
        for x in f: A[x]|=f-{x}
    return A
def energy(F,n):
    A=adj(F)
    e=sum(max(0,5-len(A[x])) for x in range(n))
    tri=sum(1 for a in range(n) for b in A[a] if b>a for c in A[a]&A[b] if c>b)
    return e+(tri-len(F))
def ring(F,v):
    fs=[f-{v} for f in F if v in f]
    nb=defaultdict(list)
    for e in fs:
        a,b=e; nb[a].append(b); nb[b].append(a)
    s=next(iter(nb)); r=[s]; p=None
    while True:
        x=[y for y in nb[r[-1]] if y!=p][0]; p=r[-1]
        if x==s: break
        r.append(x)
    return r
def flip(F):
    f=random.choice(list(F)); a,b=random.sample(list(f),2)
    fs=[g for g in F if a in g and b in g]
    c=next(iter(fs[0]-{a,b})); d=next(iter(fs[1]-{a,b}))
    if c==d or any(c in g and d in g for g in F): return None
    G=set(F); G-=set(fs); G|={frozenset((a,c,d)),frozenset((b,c,d))}
    A=adj(G)
    if len(A[a])<3 or len(A[b])<3: return None
    return G
inp=[];meta=[]
for t in range(N):
    n=random.randint(nmin,nmax)
    F={frozenset(t) for t in itertools.combinations(range(4),3)}
    for v in range(4,n):
        f=random.choice(list(F)); F.remove(f); a,b,c=f
        F|={frozenset((a,b,v)),frozenset((a,c,v)),frozenset((b,c,v))}
    E=energy(F,n); T=1.0
    for step in range(6000):
        G=flip(F)
        if G is None: continue
        E2=energy(G,n)
        if E2<=E or random.random()<math.exp((E-E2)/T): F,E=G,E2
        T=max(0.05,T*0.999)
        if E==0 and step%50==0: break
    if E: continue
    for _ in range(30):   # extra mixing within E==0 where possible
        G=flip(F)
        if G is not None and energy(G,n)==0: F=G
    A=adj(F)
    for v in range(n):
        if len(A[v])==5:
            r=ring(F,v)
            inp.append(f"{n} {v} "+" ".join(map(str,r))+" "+" ".join("1" if j in A[i] else "0" for i in range(n) for j in range(n)))
            meta.append(n)
out=subprocess.run(["./cnt"],input="\n".join(inp),capture_output=True,text=True).stdout.strip().split("\n")
best=None;viol=0;rows=[]
for n,l in zip(meta,out):
    x=list(map(int,l.split()));P,B=x[:5],x[5:]
    if len({P[u]-B[(u+2)%5]-B[(u-2)%5] for u in range(5)})!=1: viol+=1
    r=Fraction(sum(P),sum(B)) if sum(B) else None
    rows.append((r,n,P,B))
rows=[x for x in rows if x[0] is not None]; rows.sort(key=lambda x:x[0])
print("seed",seed,"samples",len(rows),"identity violations",viol)
from collections import Counter
print("min ratio",rows[0]); print("by n:",sorted(Counter(x[1] for x in rows).items())); print("equality count",sum(1 for x in rows if x[0]==Fraction(1,3))); print("largest n at equality",max([x[1] for x in rows if x[0]==Fraction(1,3)] or [0]))
