# Does EVERY planar piece D' = D - U (ring kept, any set U of interior vertices deleted) contain an interior vertex x
# with positive correlation?  If yes, the law follows for all these pieces by induction on the number of interior vertices.
import sys, subprocess, itertools
from fractions import Fraction
from collections import Counter
def table(N,alive,x):
    order=[y for y in range(len(N)) if alive[y] and y!=x]; col={}; T=Counter()
    nx=[y for y in N[x] if alive[y]]
    def rec(i,mx):
        if i==len(order):
            good=len({col[t] for t in range(5)})==3
            T[(good,4-len({col[y] for y in nx}))]+=1; return
        y=order[i]; used={col[z] for z in N[y] if z in col}
        for c in range(min(mx+1,3)+1):
            if c not in used: col[y]=c; rec(i+1,max(mx,c)); del col[y]
    rec(0,-1); return T
st=Counter(); rules=Counter(); ex=None
for n in range(7,int(sys.argv[1])+1):
    out=subprocess.run(["/home/claude/bin_plantri","-a",str(n)],capture_output=True,text=True).stdout.strip().split("\n")
    for line in out:
        nn,rest=line.split(); nn=int(nn); rot=[[ord(c)-97 for c in s] for s in rest.split(",")]; adj=[set(r) for r in rot]
        for v in range(nn):
            if len(rot[v])!=5: continue
            ring=rot[v]; keep=ring+[u for u in range(nn) if u!=v and u not in ring]; idx={u:i for i,u in enumerate(keep)}; m=len(keep)
            N=[sorted(idx[w] for w in adj[u] if w!=v) for u in keep]
            for r in range(0,m-5):
                for U in itertools.combinations(range(5,m),r):
                    alive=[True]*m
                    for u in U: alive[u]=False
                    valid={}
                    for x in range(5,m):
                        if not alive[x]: continue
                        T=table(N,alive,x)
                        Ng=sum(c for (g,a),c in T.items() if g); Nb=sum(c for (g,a),c in T.items() if not g)
                        if Ng==0: st["LAW FAILS for a smaller piece"]+=1; valid[x]=False; continue
                        if Nb==0: valid[x]=True; continue
                        Eg=Fraction(sum(a*c for (g,a),c in T.items() if g),Ng); Eb=Fraction(sum(a*c for (g,a),c in T.items() if not g),Nb)
                        valid[x]=Eg>=Eb
                    st["pieces"]+=1
                    if any(valid.values()): st["pieces with a valid vertex"]+=1
                    else:
                        st["pieces with NO valid vertex"]+=1
                        if ex is None: ex=(line,v,U)
                    deg=lambda x:sum(1 for y in N[x] if alive[y]); rn=lambda x:sum(1 for y in N[x] if y<5)
                    xs=list(valid)
                    for name,key in (("min degree",lambda x:(deg(x),x)),("max degree",lambda x:(-deg(x),x)),("most ring neighbours",lambda x:(-rn(x),x)),("fewest ring neighbours",lambda x:(rn(x),x))):
                        rules[name]+=valid[min(xs,key=key)]
print(dict(st)); print("canonical choice succeeds:",{k:"%d/%d"%(c,st["pieces"]) for k,c in rules.items()}); print("example without valid vertex:",ex)
