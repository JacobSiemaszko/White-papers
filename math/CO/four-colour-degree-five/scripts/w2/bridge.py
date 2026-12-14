# Bridge from the proved case (q=5) to the open case (q=4), derived:
#   F_D(4) = sum over sets U of interior vertices of (-1)^|U| * AO(D[U]) * F_{D-U}(5),
# where F = sum_j B_j - 3S, AO = number of acyclic orientations, and every F_{D-U}(5) >= 0 by the Kempe argument.
import sys, subprocess, itertools
from collections import defaultdict
def F_at(N,m,q,alive):
    # N: adjacency lists on vertices 0..m-1 (ring = 0..4); count extensions with q colours on alive vertices
    order=[x for x in range(m) if alive[x]]; pos={x:i for i,x in enumerate(order)}
    col={}; cnt=defaultdict(int)
    def rec(i):
        if i==len(order):
            r=tuple(col[t] for t in range(5)); cnt[len(set(r))]+=1; return
        x=order[i]; used={col[y] for y in N[x] if y in col}
        if i<5:
            # canonical ring colouring: first-occurrence order
            mx=max([col[t] for t in order[:i]],default=-1)
            for c in range(min(mx+1,q-1)+1):
                if c not in used: col[x]=c; rec(i+1); del col[x]
        else:
            for c in range(q):
                if c not in used: col[x]=c; rec(i+1); del col[x]
    rec(0)
    # cnt[4] = sum over the 5 positions of B_j (one canonical ring colouring per pattern), cnt[5] = S
    if q==4: return (3*cnt[3]-cnt[4])//5      # polynomial value of sum B - 3S at q=4, via S = (2b-p)/5
    return cnt[4]-3*cnt[5]
def AO(N,U):
    U=list(U)
    if not U: return 1
    # deletion-contraction free: count acyclic orientations via chromatic polynomial at -1 by brute force on small sets
    idx={x:i for i,x in enumerate(U)}; E=[(idx[a],idx[b]) for a in U for b in N[a] if b in idx and a<b]
    k=len(U); tot=0
    for mask in range(1<<len(E)):
        indeg=[0]*k; out=[[] for _ in range(k)]
        for t,(a,b) in enumerate(E):
            if mask>>t&1: out[a].append(b); indeg[b]+=1
            else: out[b].append(a); indeg[a]+=1
        st=[x for x in range(k) if indeg[x]==0]; seen=0
        while st:
            x=st.pop(); seen+=1
            for y in out[x]:
                indeg[y]-=1
                if indeg[y]==0: st.append(y)
        tot+=(seen==k)
    return tot
shown=0; checked=0; bad=0; neg5=0; dbg=0
for n in range(8,int(sys.argv[1])+1):
    out=subprocess.run(["/home/claude/bin_plantri","-a",str(n)],capture_output=True,text=True).stdout.strip().split("\n")
    for line in out[::max(1,len(out)//int(sys.argv[2]))]:
        nn,rest=line.split(); nn=int(nn); rot=[[ord(c)-97 for c in s] for s in rest.split(",")]; adj=[set(r) for r in rot]
        for v in range(nn):
            if len(rot[v])!=5: continue
            ring=rot[v]; keep=ring+[u for u in range(nn) if u!=v and u not in ring]; idx={u:i for i,u in enumerate(keep)}; m=len(keep)
            N=[sorted(idx[w] for w in adj[u] if w!=v) for u in keep]
            direct=F_at(N,m,4,[True]*m)
            layers=defaultdict(int); tot=0
            for r in range(m-5+1):
                for U in itertools.combinations(range(5,m),r):
                    alive=[True]*m
                    for x in U: alive[x]=False
                    f5=F_at(N,m,5,alive); neg5+=f5<0
                    term=AO(N,U)*f5; layers[r]+=term; tot+=(-1)**r*term
            checked+=1; bad+=tot!=direct
            if tot!=direct and dbg<4: dbg+=1; print("  MISMATCH direct F(4)=%d formula=%d interior=%d layers=%s"%(direct,tot,m-5,[layers[r] for r in sorted(layers)]))
            if shown<4 and m-5>=4: shown+=1; print("  interior vertices=%d  layer sums T_0..T_m = %s   alternating total = %d = F(4)"%(m-5,[layers[r] for r in sorted(layers)],tot))
            break
print("discs checked:",checked," bridge formula failures:",bad,"  negative F(5) terms:",neg5)
