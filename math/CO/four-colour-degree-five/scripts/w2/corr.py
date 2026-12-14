# Induction idea (derived):  Law(D) follows from Law(D-x) if, among 4-colourings of D-x, the number a_x of colours
# left free at x is on average at least as large when the ring is good (3 colours) as when it is bad (4 colours):
#        E[a_x | ring good]  >=  E[a_x | ring bad]          ("positive correlation")
# Test: every triangulation up to n vertices, every degree-5 vertex v, every interior vertex x of D = T - v.
import sys, subprocess
from fractions import Fraction
from collections import Counter
def table(N,m,x):
    # colourings of D-x (vertices 0..m-1 except x; ring = 0..4), 4 colours; tally (ring good?, a_x)
    order=[y for y in range(m) if y!=x]; col={}; T=Counter()
    def rec(i,mx):
        if i==len(order):
            good=len({col[t] for t in range(5)})==3
            a=4-len({col[y] for y in N[x]}); T[(good,a)]+=1; return
        y=order[i]; used={col[z] for z in N[y] if z in col}
        for c in range(min(mx+1,3)+1):
            if c not in used: col[y]=c; rec(i+1,max(mx,c)); del col[y]
    rec(0,-1); return T
st=Counter(); worst=None; degs=Counter(); viol_by_deg=Counter()
for n in range(7,int(sys.argv[1])+1):
    out=subprocess.run(["/home/claude/bin_plantri","-a",str(n)],capture_output=True,text=True).stdout.strip().split("\n")
    for line in out:
        nn,rest=line.split(); nn=int(nn); rot=[[ord(c)-97 for c in s] for s in rest.split(",")]; adj=[set(r) for r in rot]
        for v in range(nn):
            if len(rot[v])!=5: continue
            ring=rot[v]; keep=ring+[u for u in range(nn) if u!=v and u not in ring]; idx={u:i for i,u in enumerate(keep)}; m=len(keep)
            N=[sorted(idx[w] for w in adj[u] if w!=v) for u in keep]
            hasgood=False
            for x in range(5,m):
                T=table(N,m,x)
                Ng=sum(c for (g,a),c in T.items() if g); Nb=sum(c for (g,a),c in T.items() if not g)
                if Ng==0 or Nb==0: st["one class empty"]+=1; continue
                Eg=Fraction(sum(a*c for (g,a),c in T.items() if g),Ng); Eb=Fraction(sum(a*c for (g,a),c in T.items() if not g),Nb)
                d=len(N[x]); degs[d]+=1
                if Eg>=Eb: st["holds"]+=1; hasgood=True
                else:
                    st["VIOLATED"]+=1; viol_by_deg[d]+=1
                    gap=Eb-Eg
                    if worst is None or gap>worst[0]: worst=(gap,line,v,d,float(Eg),float(Eb),3*Ng>=Nb)
            if m>5: st["discs with at least one valid x" if hasgood else "discs with NO valid x"]+=1
print(dict(st)); print("tested x by degree:",dict(sorted(degs.items())),"violations by degree:",dict(sorted(viol_by_deg.items())))
print("worst:",worst)
