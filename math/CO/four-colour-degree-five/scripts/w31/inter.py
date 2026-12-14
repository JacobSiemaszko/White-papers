# For every degree-5 vertex case: group the (colouring, particle) incidences by the INTERIOR part of the family (2-colouring) that the particle move keeps,
# and add the drifts (+1 free, -1 rotation, +3 jump).  Question: is the sum >= 0 for every interior 2-colouring?
# usage: plantri [-m5] -a N | python3 inter.py
import sys
sys.path.insert(0,'/home/claude/w25')
from arcs import D5
from collections import defaultdict, Counter
tot=Counter(); worst=None; ex=[]
for line in sys.stdin:
    parts=line.split(); n=int(parts[0]); rots=parts[1].split(',')
    for v in range(n):
        if len(rots[v])!=5: continue
        d=D5(line,v); m=d.m; tot['cases']+=1
        if m<=5: continue
        S=defaultdict(int); cnt=defaultdict(Counter)
        for c in d.cols:
            kind,j,sing,x=d.info(c); L=d.legs(c)
            for a,i in enumerate(sing):
                z=L[sing[1-a]]                       # value of the other single leg: edges inside the classes of the kept family have this value
                # functional phi with phi(z)=0, phi = 1 on the other two non-zero values:  phi(col) = parity of <col, w> for a suitable w
                w=[w for w in (1,2,3) if bin(z&w).count('1')%2==0][0]
                f=[bin(c[u]&w).count('1')&1 for u in range(5,m)]
                if f[0]: f=[1-b for b in f]
                c2,leg=d.move(c,i); k2=d.info(c2)[0]
                dr=(1 if k2=='P' else -1) if kind=='B' else (1 if k2=='B' else 3)
                key=tuple(f); S[key]+=dr; cnt[key][dr]+=1
        for key,s in S.items():
            tot['interior 2-colourings']+=1
            if s<0:
                tot['NEGATIVE']+=1
                if len(ex)<4: ex.append((n,v,s,dict(cnt[key])))
            elif s==0: tot['zero']+=1
            if cnt[key][-1]>0: tot['with rotations']+=1
print(dict(tot)); print("examples of negative sums (n, v, sum, drift counts):",ex)
