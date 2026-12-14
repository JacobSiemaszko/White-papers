# (a) The ten class sizes of a disc form a circulation on the regular tournament on Z_5:  P_u + B_{u-1} = P_{u+1} + B_{u+2}  for every u.
# (b) Gear lemma on pure cycles: a ring vertex of degree 5 in T has exactly two inner neighbours and their winding numbers add up to -2.
import sys, subprocess
sys.path.insert(0,'/home/claude/w25')
from arcs import D5, sigma
from collections import Counter
tot=0; bad=0
for n in (8,9,10,11):
    out=subprocess.run(['/home/claude/bin_plantri','-a',str(n)],capture_output=True,text=True).stdout.split('\n')
    for line in out:
        if not line.strip(): continue
        rots=line.split()[1].split(',')
        for v in range(n):
            if len(rots[v])!=5: continue
            d=D5(line,v); P=[0]*5; B=[0]*5
            for c in d.cols:
                k,j,sing,x=d.info(c)
                (P if k=='P' else B)[j]+=1
            tot+=1
            if any(P[u]+B[(u-1)%5]!=P[(u+1)%5]+B[(u+2)%5] for u in range(5)): bad+=1
print("(a) discs checked:",tot," violations of the circulation law:",bad)
