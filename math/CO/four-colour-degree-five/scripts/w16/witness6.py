from kcone import *
R=Ring(6); n=6
def Qk(k):
    f={}
    for c in R.classes:
        if c[(k-1)%n]==c[(k+1)%n]: f[c]=0; continue
        five=[c[i] for i in range(n) if i!=k]; f[c]=3 if len(set(five))==3 else -1
    return f
Q=[Qk(k) for k in range(6)]
orbs=list(R.orbits.values()); no=len(orbs); nc=len(R.classes)
# variables: m_O (no), N_c (nc)
A_eq=[];b_eq=[]
for w in R.W:
    row=np.zeros(no+nc)
    for oi,mem in enumerate(orbs):
        row[oi]+=mem.count(w)
    row[no+R.cidx[R.canon(w)]]-=1
    A_eq.append(row); b_eq.append(0)
row=np.zeros(no+nc); row[no:]=1; A_eq.append(row); b_eq.append(1)
A_ub=[];b_ub=[]
for l in range(1,6):
    row=np.zeros(no+nc)
    for c in R.classes: row[no+R.cidx[c]]=-Q[l][c]
    A_ub.append(row); b_ub.append(0)
cost=np.zeros(no+nc)
for c in R.classes: cost[no+R.cidx[c]]=Q[0][c]
res=linprog(cost,A_ub=np.array(A_ub),b_ub=b_ub,A_eq=np.array(A_eq),b_eq=b_eq,bounds=[(0,None)]*(no+nc),method="highs")
print(res.status,"min Q0 with total 1:",res.fun)
N=res.x[no:]
sc=1/min(x for x in N if x>1e-9)
for c in R.classes:
    if N[R.cidx[c]]>1e-9: print(c,round(N[R.cidx[c]]*sc,3),"Qs:",[Q[k][c] for k in range(6)])
print("Q values:",[round(sum(Q[k][c]*N[R.cidx[c]] for c in R.classes)*sc,3) for k in range(6)])
