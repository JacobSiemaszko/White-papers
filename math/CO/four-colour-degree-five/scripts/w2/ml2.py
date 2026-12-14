# Weakened multi-hole law with a scale s in (0,1]:  sum_c prod_{x in S} ( a_x(c) - s * 2^(3-deg x) ) >= 0.
# s = 1 is the sharp version (fails for some pairs). Any fixed s > 0 would still give the four colour theorem by the same induction.
# For each (T,S) find the largest s0 such that the law holds on [0,s0]; report the minimum over all cases, by |S| and n.
import sys, subprocess, itertools, numpy as np
from collections import defaultdict
from ml import indep_sets
def moments(n,adj,S):
    Sset=set(S); order=[y for y in range(n) if y not in Sset]
    seen=[order[0]]
    while len(seen)<len(order):
        seen.append(max((y for y in order if y not in seen),key=lambda y:len(adj[y]&set(seen))))
    order=seen; col={}; k=len(S); N=[0]*(1<<k); nb=[sorted(adj[x]) for x in S]
    def rec(i,mx):
        if i==len(order):
            a=[4-len({col[y] for y in nbx}) for nbx in nb]
            for R in range(1<<k):
                p=1
                for j in range(k):
                    if R>>j&1: p*=a[j]
                    if p==0: break
                N[R]+=p
            return
        y=order[i]; used={col[z] for z in adj[y] if z in col}
        for c in range(min(mx+1,3)+1):
            if c not in used: col[y]=c; rec(i+1,max(mx,c)); del col[y]
    rec(0,-1); return N
def first_root(n,adj,S):
    k=len(S); N=moments(n,adj,S); mu=[2.0**(3-len(adj[x])) for x in S]
    coef=[0.0]*(k+1)          # polynomial in s
    for R in range(1<<k):
        m=k-bin(R).count("1"); w=1.0
        for j in range(k):
            if not R>>j&1: w*=mu[j]
        coef[m]+=(-1)**m*w*N[R]
    roots=np.roots(coef[::-1]) if any(abs(c)>0 for c in coef[1:]) else []
    pos=[r.real for r in roots if abs(r.imag)<1e-9 and r.real>1e-12]
    # law holds on [0,s0] where s0 = smallest positive root at which the sign actually changes
    s0=9.0
    for r in sorted(pos):
        val=lambda s:sum(c*s**i for i,c in enumerate(coef))
        if val(r*1.0001)<-1e-9*abs(coef[0]): s0=r; break
    return s0
best=defaultdict(lambda:(9.0,None))
for n in range(6,int(sys.argv[1])+1):
    out=subprocess.run(["/home/claude/bin_plantri","-a",str(n)],capture_output=True,text=True).stdout.strip().split("\n")
    for line in out:
        nn,rest=line.split(); nn=int(nn); adj=[set(ord(c)-97 for c in s) for s in rest.split(",")]
        for S in indep_sets(nn,adj,int(sys.argv[2])):
            if len(S)<2: continue
            s0=first_root(nn,adj,S)
            key=(len(S),nn)
            if s0<best[key][0]: best[key]=(s0,(line,S,[len(adj[x]) for x in S]))
print("largest valid scale s0 (minimum over all cases); 9.0 means no sign change found")
for key in sorted(best): print("  |S|=%d n=%d : %.4f   %s"%(key[0],key[1],best[key][0],best[key][1][2] if best[key][1] else ""))
