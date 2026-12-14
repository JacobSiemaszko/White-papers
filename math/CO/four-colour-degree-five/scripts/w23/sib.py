# Sibling sets: c, rho c, rho' c, rho rho' c  (rho = swap all inner chains of the X pair containing mu, rho' = of the other X pair).
# All four have the same ring pattern.  Tabulate the types of the four siblings (A, B1/B2 by which particle is free, C; G0,G1a/G1b,G2).
import sys
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4'); sys.path.insert(0,'/home/claude/w23')
from orbits import D5
from gsub import roles
from gclass import chains_of_pair, swap
from collections import Counter
def bits(d,c):
    kind,j,sing,x=d.info(c)
    if kind=='B': la,lb=(j+1)%5,(j+3)%5
    else: la,lb=j,(j-1)%5
    r=[]
    for i in (la,lb):
        c2,leg=d.move(c,i); r.append(d.info(c2)[0])
    if kind=='B': return 'B',tuple(int(t=='P') for t in r)   # 1 = free
    return 'G',tuple(int(t=='B') for t in r)                 # 1 = free (leads to bad), 0 = jump
pat=Counter(); n4=Counter()
for ln in sys.stdin:
    ln=ln.strip()
    if not ln: continue
    parts=ln.split(); rot=parts[1].split(',')
    for v in range(len(rot)):
        if len(rot[v])!=5: continue
        d=D5(ln,v); idx=d.index; seen=set()
        for c in d.cols:
            if c in seen: continue
            kind,rp=roles(d,c)
            def tau(c0,nm):
                k,l=roles(d,c0)[1][nm]; inner=[K for K in chains_of_pair(d,c0,k,l) if min(K)>4]
                return swap(c0,set().union(*inner),k,l) if inner else c0
            a=tau(c,'Xm'); b=tau(c,'Xo'); ab=tau(a,'Xo')
            sibs=[c,a,b,ab]; S=set(sibs); seen|=S
            kb=[bits(d,s) for s in sibs]
            key=(kb[0][0],len(S),tuple(sorted(k[1] for k in kb)) if len(S)==4 else tuple(sorted({s:bits(d,s)[1] for s in S}.values())))
            pat[key]+=1
for k,v in sorted(pat.items()): print(k,v)
