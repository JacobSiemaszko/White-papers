# Exact identities per class (j mod 5), checked case by case.
#  g_u, b_j: numbers of good / bad colourings per class;  A_j, C_j: bad colourings of class j with two / no free moves;
#  R[q]: rotation steps between B_{q+2} and B_{q+4};  J[q]: jump steps between P_q and P_{q+1};  Q = (3 good - bad)/5;  e = (2 bad - good)/5.
# Claims:  Q = g_j + A_j - C_j + J[j+1] + J[j+3]   and   Q = g_{q+2} + g_{q+4} + J[q] - R[q]   and   e = b_{q+3} + R[q] - J[q]   for every j, q.
import sys
from arcs import *
from collections import Counter
def check(line,v,tot):
    d=D5(line,v); g=[0]*5; b=[0]*5; A=[0]*5; C=[0]*5; R=[0]*5; J=[0]*5
    for c in d.cols:
        kind,j,sing,x=d.info(c)
        nb=[d.move(c,i)[0] for i in sing]; kn=[d.info(n) for n in nb]
        if kind=='P':
            g[j]+=1
            for (k2,j2,_,_) in kn:
                if k2=='P':
                    q=j if j2==(j+1)%5 else j2; assert {j,j2}=={q,(q+1)%5}; J[q]+=1      # each jump step is seen from both ends
        else:
            b[j]+=1; free=sum(1 for k in kn if k[0]=='P')
            if free==2: A[j]+=1
            if free==0: C[j]+=1
            for (k2,j2,_,_) in kn:
                if k2=='B':
                    assert (j2-j)%5 in (2,3)
                    lo=j if (j2-j)%5==2 else j2; q=(lo-2)%5; R[q]+=1
    assert all(x%2==0 for x in R+J); R=[x//2 for x in R]; J=[x//2 for x in J]
    G=sum(g); B=sum(b); assert (3*G-B)%5==0 and (2*B-G)%5==0; Q=(3*G-B)//5; e=(2*B-G)//5
    for j in range(5):
        tot['id1 ok' if Q==g[j]+A[j]-C[j]+J[(j+1)%5]+J[(j+3)%5] else 'id1 FAIL']+=1
        tot['id2 ok' if Q==g[(j+2)%5]+g[(j+4)%5]+J[j]-R[j] else 'id2 FAIL']+=1
        tot['id3 ok' if e==b[(j+3)%5]+R[j]-J[j] else 'id3 FAIL']+=1
    tot['cases']+=1
if __name__=="__main__":
    tot=Counter()
    for ln in sys.stdin:
        ln=ln.strip()
        if not ln: continue
        rot=ln.split()[1].split(',')
        for v in range(len(rot)):
            if len(rot[v])==5: check(ln,v,tot)
    print(dict(tot))
