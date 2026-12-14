# Per-ring-colouring extension polynomials at a degree-5 vertex:
#   P_u(q): ring uses 3 colours (vertex u alone), B_j(q): 4 colours (j-1 and j+1 equal), S(q): 5 distinct colours.
# Checks: (1) P_u = B_{u+2} + B_{u-2} - S for all q;  (2) the real-q fraction law  <=>  sum_j B_j >= 3 S;
#         (3) sign of F(q) = sum_j B_j(q) - 3 S(q) on all triangulations up to n vertices.
import sys, subprocess
from collections import defaultdict
def ff(x,k):
    r=1.0
    for j in range(k): r*=(x-j)
    return r
def ringdata(nn,adj,v,ring):
    keep=ring+[u for u in range(nn) if u!=v and u not in ring]; idx={u:i for i,u in enumerate(keep)}; m=len(keep)
    N=[sorted(idx[w] for w in adj[u] if w!=v) for u in keep]
    col=[-1]*m; tally=defaultdict(int)
    def rec(i,mx):
        if i==m:
            r=tuple(col[:5]); rc=len(set(r)); tally[(r,mx+1-rc)]+=1; return
        used={col[u] for u in N[i] if u<i}
        for c in range(mx+2):
            if c not in used:
                col[i]=c; rec(i+1,max(mx,c)); col[i]=-1
    rec(0,-1)
    P=[defaultdict(int) for _ in range(5)]; B=[defaultdict(int) for _ in range(5)]; S=defaultdict(int)
    for (r,k),cnt in tally.items():
        rc=len(set(r))
        if rc==5: S[k]+=cnt
        elif rc==3:
            u=[i for i in range(5) if r.count(r[i])==1][0]; P[u][k]+=cnt
        else:
            a=[i for i in range(5) if r.count(r[i])==2]
            mid=(a[0]+1)%5 if (a[0]+2)%5==a[1] else (a[1]+1)%5
            B[mid][k]+=cnt
    return P,B,S
def ev(d,base,q): return sum(c*ff(q-base,k) for k,c in d.items())
QS=[3.9,4.0,4.3,4.7,5.0,6.0,7.0]
minF={q:9e18 for q in QS}; relerr=0.0; cases=0; mism=0
for n in range(7,int(sys.argv[1])+1):
    out=subprocess.run(["/home/claude/bin_plantri","-a",str(n)],capture_output=True,text=True).stdout.strip().split("\n")
    for line in out:
        nn,rest=line.split(); nn=int(nn); rot=[[ord(c)-97 for c in s] for s in rest.split(",")]; adj=[set(r) for r in rot]
        for v in range(nn):
            if len(rot[v])!=5: continue
            P,B,S=ringdata(nn,adj,v,rot[v]); cases+=1
            for q in QS:
                p=[ev(P[u],3,q) for u in range(5)]; b=[ev(B[j],4,q) for j in range(5)]; s=ev(S,5,q)
                for u in range(5):
                    relerr=max(relerr,abs(p[u]-(b[(u+2)%5]+b[(u-2)%5]-s))/(1+abs(p[u])))
                F=sum(b)-3*s; minF[q]=min(minF[q],F)
                c3=q*(q-1)*(q-2)
                PT=c3*(q-3)*(sum(p)+(q-4)*sum(b)+(q-4)*(q-5)*s); PD=c3*(sum(p)+(q-3)*sum(b)+(q-3)*(q-4)*s)
                if PD>1e-9:
                    law=PT/PD-(q-3)**3/(q-2)**2
                    if (law<-1e-7)!=(F<-1e-7): mism+=1
print("degree-5 cases:",cases,"  max error in identity P_u = B_{u+2}+B_{u-2}-S:",relerr,"  law vs (sum B >= 3S) sign mismatches:",mism)
for q in QS: print("  q=%.1f   min over all cases of  sum_j B_j - 3 S  = %+.4f"%(q,minF[q]))
