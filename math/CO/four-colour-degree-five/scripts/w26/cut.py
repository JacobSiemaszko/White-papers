# (1) Clean-cut formula, on every orbit of the particle moves and every j:
#       Q = A_j + A_{j+2} + N_BB - N_CC + J[j] + J[j+1] + J[j+3]
#     N_CC = rotation steps from B_j to B_{j+2} between two locked colourings, N_BB = rotation steps between two colourings that each have a free move.
# (2) Crossing lemma: for a rotation step c -> c' (c in B_j, special vertex a; c' in B_{j+2}, special vertex b) between two locked colourings,
#     the chain joining a and p=n_{j+3} in c and the chain joining b and q=n_{j+4} in c' have a common vertex inside the pocket of the step,
#     and the two colourings differ there.
import sys
sys.path.insert(0,'/home/claude/w25'); sys.path.insert(0,'/home/claude/w24')
from arcs import *
from collections import Counter
def chain(d,c,v0,p,q):
    K={v0}; st=[v0]
    while st:
        x=st.pop()
        for y in d.N[x]:
            if y not in K and c[y] in (p,q): K.add(y); st.append(y)
    return K
def check(line,v,tot):
    d=D5(line,v); seen=set()
    info={c:d.info(c) for c in d.cols}
    sg={c:sigma(d,c) for c in d.cols}; inv={sg[c]:c for c in d.cols}
    def free(c): return (info[sg[c]][0]=='P')+(info[inv[c]][0]=='P')
    for c0 in d.cols:
        if c0 in seen: continue
        orb=[]; c=c0
        while c not in seen: seen.add(c); orb.append(c); c=sg[c]
        g=sum(info[c][0]=='P' for c in orb); b=len(orb)-g; Q=(3*g-b)//5
        A=[0]*5; J=[0]*5; NCC=[0]*5; NBB=[0]*5
        for c in orb:
            kind,j,sing,x=info[c]; s1=sg[c]; k1,j1,_,_=info[s1]
            if kind=='P':
                if k1=='P':
                    q=j if j1==(j+1)%5 else j1; J[q]+=1
            else:
                if free(c)==2: A[j]+=1
                if k1=='B':
                    assert j1==(j+2)%5      # forward rotation goes from B_j to B_{j+2}
                    f0=free(c); f1=free(s1)
                    if f0==0 and f1==0:
                        NCC[j]+=1
                        # crossing lemma
                        a=j; bb=(j+2)%5; p=(j+3)%5; q=(j+4)%5; m=(j+1)%5
                        cc=c; c2=None
                        # labelled image: flip the pocket of the move
                        arc,end=trace(d,cc,m,{x,d.legs(cc)[m]}); assert end==j
                        S=side(d,arc,m); t=x^d.legs(cc)[m]
                        l=list(cc)
                        for u in S: l[u]^=t
                        c2=tuple(l)
                        K1=chain(d,cc,a,cc[a],cc[p]); K2=chain(d,c2,bb,c2[bb],c2[q])
                        assert p in K1 and q in K2
                        common=K1&K2
                        ok=bool(common) and all(u in S and cc[u]!=c2[u] for u in common)
                        tot['crossing lemma ok' if ok else 'crossing lemma FAIL']+=1
                        tot['pocket size 1']+=(len(S)==1)
                    if f0>=1 and f1>=1: NBB[j]+=1
        ok=all(Q==A[j]+A[(j+2)%5]+NBB[j]-NCC[j]+J[j]+J[(j+1)%5]+J[(j+3)%5] for j in range(5))
        tot['orbits']+=1; tot['cut formula ok' if ok else 'cut formula FAIL']+=1
tot=Counter()
for ln in sys.stdin:
    ln=ln.strip()
    if not ln: continue
    rot=ln.split()[1].split(',')
    for v in range(len(rot)):
        if len(rot[v])==5: check(ln,v,tot)
print(dict(tot))
