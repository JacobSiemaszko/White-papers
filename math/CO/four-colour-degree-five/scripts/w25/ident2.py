# The two exact formulas for Q = (3 good - bad)/5, checked on every single orbit of the particle moves (sigma-orbit):
#   Q = g_j + A_j - C_j + J[j+1] + J[j+3]      and      Q = g_j + g_{j+2} + J[j+3] - R_j      for all j
# (J[k] = jump steps between P_k and P_{k+1}; R_j = rotation steps between B_j and B_{j+2}; all counted inside the orbit).
import sys
from arcs import *
from collections import Counter
def check(line,v,tot):
    d=D5(line,v); seen=set()
    for c0 in d.cols:
        if c0 in seen: continue
        orb=[]; c=c0
        while c not in seen: seen.add(c); orb.append(c); c=sigma(d,c)
        g=[0]*5; b=[0]*5; A=[0]*5; C=[0]*5; R=[0]*5; J=[0]*5
        for c in orb:
            kind,j,sing,x=d.info(c); s1=sigma(d,c); k1,j1,_,_=d.info(s1); t1=sigma_inv(d,c); k0=d.info(t1)[0]
            if kind=='P':
                g[j]+=1
                if k1=='P':                                  # jump step c -> s1
                    q=j if j1==(j+1)%5 else j1; assert {j,j1}=={q,(q+1)%5}; J[q]+=1
            else:
                b[j]+=1; free=(k1=='P')+(k0=='P')
                if free==2: A[j]+=1
                if free==0: C[j]+=1
                if k1=='B':                                  # rotation step c -> s1
                    assert (j1-j)%5 in (2,3); lo=j if (j1-j)%5==2 else j1; R[lo]+=1
        G=sum(g); B=sum(b); assert (3*G-B)%5==0; Q=(3*G-B)//5
        ok1=all(Q==g[j]+A[j]-C[j]+J[(j+1)%5]+J[(j+3)%5] for j in range(5))
        ok2=all(Q==g[j]+g[(j+2)%5]+J[(j+3)%5]-R[j] for j in range(5))
        tot['orbits']+=1; tot['formula 1 ok' if ok1 else 'formula 1 FAIL']+=1; tot['formula 2 ok' if ok2 else 'formula 2 FAIL']+=1
tot=Counter()
for ln in sys.stdin:
    ln=ln.strip()
    if not ln: continue
    rot=ln.split()[1].split(',')
    for v in range(len(rot)):
        if len(rot[v])==5: check(ln,v,tot); tot['cases']+=1
print(dict(tot))
