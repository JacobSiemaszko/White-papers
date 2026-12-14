# Real-q version of the fraction law.  Exact identity (derived):  P(T,q) = sum_i P(T_i,q) + (q-5) P(T-v,q)  at a degree-5 vertex.
# Candidate law for every degree d and real q:   P(T,q)/P(T-v,q)  >=  (q-3)^(d-2) / (q-2)^(d-3)   (value for chord-triangulated polygons).
import sys, subprocess, itertools
from fractions import Fraction
def chrom_coeffs(n,adj):
    # a[k] = number of partitions of the vertices into exactly k independent sets
    a=[0]*(n+2); col=[-1]*n
    order=sorted(range(n),key=lambda v:-len(adj[v]))
    seen=[order[0]]
    while len(seen)<n:
        best=max((v for v in range(n) if v not in seen),key=lambda v:len(adj[v]&set(seen))); seen.append(best)
    order=seen
    def rec(i,mx):
        if i==n: a[mx+1]+=1; return
        v=order[i]; used={col[u] for u in adj[v] if col[u]>=0}
        for c in range(mx+2):
            if c not in used:
                col[v]=c; rec(i+1,max(mx,c)); col[v]=-1
    rec(0,-1); return a
def evalP(a,q):
    tot=0.0
    for k,ak in enumerate(a):
        if ak:
            ff=1.0
            for j in range(k): ff*=(q-j)
            tot+=ak*ff
    return tot
QS=[3.0,3.3,3.618,3.8,3.9,3.95,4.0,4.05,4.2,4.5,4.8,5.0,5.5,6.0,7.0,10.0]
neg={}
worst={(d,q):(9e9,None) for d in (4,5,6,7) for q in QS}; cnt={d:0 for d in (4,5,6,7)}
for n in range(6,int(sys.argv[1])+1):
    out=subprocess.run(["/home/claude/bin_plantri","-a",str(n)],capture_output=True,text=True).stdout.strip().split("\n")
    for line in out:
        nn,rest=line.split(); nn=int(nn); adj=[set(ord(c)-97 for c in s) for s in rest.split(",")]
        aT=chrom_coeffs(nn,adj)
        for v in range(nn):
            d=len(adj[v])
            if d not in cnt: continue
            keep=[u for u in range(nn) if u!=v]; idx={u:i for i,u in enumerate(keep)}
            adjD=[{idx[w] for w in adj[u] if w!=v} for u in keep]
            aD=chrom_coeffs(nn-1,adjD); cnt[d]+=1
            for q in QS:
                pd=evalP(aD,q); bound=(q-3)**(d-2)/(q-2)**(d-3)
                if pd<=1e-9: neg[(d,q)]=neg.get((d,q),0)+1; continue
                r=evalP(aT,q)/pd
                if r-bound<worst[(d,q)][0]: worst[(d,q)]=(r-bound,line)
print("vertex cases by degree:",cnt)
print("min of [ratio - bound] (>= 0 means the law holds); in brackets: cases skipped because P(T-v,q) <= 0")
print("  q    "+"  ".join("d=%d   "%d for d in (4,5,6,7)))
for q in QS: print(" %4.2f  "%q+"  ".join("%+.5f[%d]"%(worst[(d,q)][0],neg.get((d,q),0)) for d in (4,5,6,7)))
