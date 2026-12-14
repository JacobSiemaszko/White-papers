# Express the two virtual quantities W(4) and z(4) through honest counts of 4-colourings sorted by Kempe type.
import sys, subprocess, math, numpy as np
from collections import defaultdict
def data(nn,adj,v,ring):
    keep=ring+[u for u in range(nn) if u!=v and u not in ring]; idx={u:i for i,u in enumerate(keep)}; m=len(keep)
    N=[sorted(idx[w] for w in adj[u] if w!=v) for u in keep]
    col=[-1]*m; wk=defaultdict(int); sk=defaultdict(int); zk=defaultdict(int); T=defaultdict(int)
    def conn(a,b,c1,c2):
        seen={a}; st=[a]
        while st:
            x=st.pop()
            if x==b: return True
            for y in N[x]:
                if y not in seen and col[y] in (c1,c2): seen.add(y); st.append(y)
        return False
    def rec(i,mx):
        if i==m:
            r=col[:5]; rc=len(set(r)); k=mx+1-rc
            if rc==5:
                J=sum(1 for t in range(5) if conn(t,(t+2)%5,col[t],col[(t+2)%5])); wk[k]+=2-J; sk[k]+=1
            elif rc==4:
                a=[t for t in range(5) if r.count(r[t])==2]
                if k>=1:
                    zk[k]+=sum(1 for g in set(col)-set(r) if conn(a[0],a[1],col[a[0]],g))
                else:
                    j=(a[0]+1)%5 if (a[0]+2)%5==a[1] else (a[1]+1)%5     # middle
                    lo,hi=(j-1)%5,(j+1)%5; beta=col[lo]
                    j1=conn(lo,hi,beta,col[(j+2)%5]); j2=conn(lo,hi,beta,col[(j+3)%5])
                    T["A" if (j1 and j2) else "C" if not (j1 or j2) else "B"]+=1
            elif rc==3 and k<=1:
                u=[t for t in range(5) if r.count(r[t])==1][0]
                d=({0,1,2,3}-set(r)).pop() if len(set(col))==4 else None
                if d is None: T["G_3col"]+=1
                else:
                    x=conn((u+1)%5,(u+3)%5,col[(u+1)%5],d); y=conn((u+2)%5,(u+4)%5,col[(u+2)%5],d)
                    T["G%d"%(x+y)]+=1
            return
        used={col[u] for u in N[i] if u<i}
        for c in range(mx+2):
            if c not in used:
                col[i]=c; rec(i+1,max(mx,c)); col[i]=-1
    rec(0,-1)
    f=lambda d,sh: sum((-1)**(k-sh)*math.factorial(k-sh)*c for k,c in d.items())
    return f(wk,0),f(zk,1),f(sk,0),T
rows=[]
for n in range(7,int(sys.argv[1])+1):
    out=subprocess.run(["/home/claude/bin_plantri","-a",str(n)],capture_output=True,text=True).stdout.strip().split("\n")
    for line in out:
        nn,rest=line.split(); nn=int(nn); rot=[[ord(c)-97 for c in s] for s in rest.split(",")]; adj=[set(r) for r in rot]
        for v in range(nn):
            if len(rot[v])!=5: continue
            W4,z4,S4,T=data(nn,adj,v,rot[v]); rows.append((W4,z4,S4,T))
keys=["A","B","C","G0","G1","G2","G_3col"]
X=np.array([[r[3][k] for k in keys] for r in rows],float)
for name,idx in (("W(4)",0),("z(4)",1),("S(4)",2)):
    y=np.array([r[idx] for r in rows],float)
    coef,res,rk,sv=np.linalg.lstsq(X,y,rcond=None); err=np.abs(X@coef-y).max()
    print("%s = "%name+" ".join("%+.3f*%s"%(c,k) for c,k in zip(coef,keys)),"   max error %.2e  (rank %d of %d)"%(err,rk,len(keys)))
print("cases",len(rows))
# direct check of the exact identity and of the conjecture in Kempe-type form
ok_id=sum(1 for r in rows if 2*r[3]["A"]+r[3]["B"]==2*(r[3]["G0"]+r[3]["G_3col"])+r[3]["G1"])
slack=[4*r[3]["A"]+r[3]["B"]+3*r[3]["G1"]+6*r[3]["G2"]-2*r[3]["C"] for r in rows]
zchk=sum(1 for r in rows if 2*r[1]==2*r[3]["G2"]+r[3]["G1"])
print("identity 2A+B = 2G0+G1 holds in %d of %d cases;  z(4) = G2 + G1/2 holds in %d;  min of [4A+B+3G1+6G2-2C] = %d (tight cases: %d)"%(ok_id,len(rows),zchk,min(slack),sum(1 for s in slack if s==0)))
print("cases with C > 0:",sum(1 for r in rows if r[3]["C"]>0),"  max C/(A+B+C):",max(r[3]["C"]/max(1,r[3]["A"]+r[3]["B"]+r[3]["C"]) for r in rows))
