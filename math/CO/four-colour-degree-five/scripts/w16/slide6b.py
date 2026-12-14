from kcone import *
R=Ring(6); n=6
def Qk(k):
    f={}
    for c in R.classes:
        if c[(k-1)%n]==c[(k+1)%n]: f[c]=0; continue
        five=[c[i] for i in range(n) if i!=k]; f[c]=3 if len(set(five))==3 else -1
    return f
Q=[Qk(k) for k in range(6)]
print("orbits",len(R.orbits))
print("(a) Q0>=0 from Kempe consistency on the ring of six:",R.prove(Q[0])[0])
ok,lam,z=R.prove(Q[0],extra=Q[1:])
print("(b) Q0 >= sum lambda_l Q_l, lambda>=0 unbounded:",ok, None if lam is None else [round(x,4) for x in lam])
# which single neighbours help?
for sub in [(1,5),(2,4),(3,),(1,2,4,5),(1,3,5),(2,3,4)]:
    ok,lam,z=R.prove(Q[0],extra=[Q[l] for l in sub]); print("   using",sub,":",ok,None if lam is None else [round(x,4) for x in lam])
