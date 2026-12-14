# Check the derived formula:  sum_j B_j(4) - 3 S(4)  =  W(4),  where for q >= 5
#   W(q) = sum over colourings with 5 different ring colours of (2 - number of joined pairs),
# a non-negative count ("spare Kempe swaps"), continued to q = 4 as an alternating sum:
#   W(4) = sum_k (-1)^k k! w_k ,   w_k = weighted count of such colourings with exactly k colours not on the ring.
import sys, subprocess, math
from collections import defaultdict
def data(nn,adj,v,ring):
    keep=ring+[u for u in range(nn) if u!=v and u not in ring]; idx={u:i for i,u in enumerate(keep)}; m=len(keep)
    N=[sorted(idx[w] for w in adj[u] if w!=v) for u in keep]
    col=[-1]*m; beta0=[0]; wk=defaultdict(int); sk=defaultdict(int); zk=defaultdict(int); maxJ=[0]
    def joined(a,b):
        ca,cb=col[a],col[b]; seen={a}; st=[a]
        while st:
            x=st.pop()
            if x==b: return True
            for y in N[x]:
                if y not in seen and col[y] in (ca,cb): seen.add(y); st.append(y)
        return False
    def rec(i,mx):
        if i==m:
            r=col[:5]; rc=len(set(r)); k=mx+1-rc
            if rc==4 and k==0: beta0[0]+=1
            elif rc==4:
                a=[t for t in range(5) if r.count(r[t])==2]
                # extra classes g that join the repeated pair through a two-colour chain
                cnt=0
                for g in set(col)-set(r):
                    ca=col[a[0]]; seen={a[0]}; st=[a[0]]; ok=False
                    while st:
                        x=st.pop()
                        if x==a[1]: ok=True;break
                        for y in N[x]:
                            if y not in seen and col[y] in (ca,g): seen.add(y); st.append(y)
                    cnt+=ok
                zk[k]+=cnt
            elif rc==5:
                J=sum(1 for t in range(5) if joined(t,(t+2)%5)); maxJ[0]=max(maxJ[0],J)
                wk[k]+=2-J; sk[k]+=1
            return
        used={col[u] for u in N[i] if u<i}
        for c in range(mx+2):
            if c not in used:
                col[i]=c; rec(i+1,max(mx,c)); col[i]=-1
    rec(0,-1)
    return beta0[0],wk,sk,maxJ[0],zk
zs=[];Ws=[];cases=bad=0; mj=0; shown=0; ratios=[]
for n in range(7,int(sys.argv[1])+1):
    out=subprocess.run(["/home/claude/bin_plantri","-a",str(n)],capture_output=True,text=True).stdout.strip().split("\n")
    for line in out:
        nn,rest=line.split(); nn=int(nn); rot=[[ord(c)-97 for c in s] for s in rest.split(",")]; adj=[set(r) for r in rot]
        for v in range(nn):
            if len(rot[v])!=5: continue
            b4,wk,sk,J,zk=data(nn,adj,v,rot[v]); mj=max(mj,J); cases+=1
            W4=sum((-1)**k*math.factorial(k)*c for k,c in wk.items()); S4=sum((-1)**k*math.factorial(k)*c for k,c in sk.items())
            z4=sum((-1)**(k-1)*math.factorial(k-1)*c for k,c in zk.items()); zs.append(z4); Ws.append(W4)
            if b4-3*S4!=W4+z4: bad+=1
            pos=sum(math.factorial(k)*c for k,c in wk.items() if k%2==0); neg=sum(math.factorial(k)*c for k,c in wk.items() if k%2==1)
            if pos+neg: ratios.append((W4,pos,neg))
            if nn==int(sys.argv[1]) and shown<3 and len(wk)>=4:
                shown+=1; print("  example: w_k =",[wk[k] for k in sorted(wk)],"-> W(4) =",W4,"  (b(4)=%d, S(4)=%d)"%(b4,S4))
print("min z(4):",min(zs),"max z(4):",max(zs),"min W(4):",min(Ws),"max W(4):",max(Ws))
print("cases",cases,"  formula b(4)-3S(4)=W(4)+z(4) fails in",bad,"cases;  max joined pairs seen:",mj,";  min W(4):",min(r[0] for r in ratios))
r=max(ratios,key=lambda t:(t[1]+t[2])/(abs(t[0])+1)); print("largest cancellation: positive part %d, negative part %d, result %d"%(r[1],r[2],r[0]))
