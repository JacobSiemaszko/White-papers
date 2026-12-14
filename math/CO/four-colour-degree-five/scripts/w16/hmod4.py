import sys, subprocess
from collections import Counter
from heawood import DD
out=subprocess.run(['/home/claude/bin_plantri']+sys.argv[1:],capture_output=True,text=True).stdout
tab=Counter()
for line in out.splitlines():
    parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
    for v in range(n):
        if len(rot[v])!=5: continue
        d=DD(line,v)
        for c in d.cols:
            L=d.legs(c); x=max(set(L),key=L.count); sing=[i for i in range(5) if L[i]!=x]
            role={i:(1 if (x,L[i],x^L[i]) in ((1,2,3),(2,3,1),(3,1,2)) else -1) for i in sing}
            p=[i for i in sing if role[i]==1][0]; q=[i for i in sing if role[i]==-1][0]
            tab[((q-p)%5, d.H(c)%4, d.m%2)]+=1
for k,v in sorted(tab.items()): print("d=%d  H mod 4 = %d  (m mod 2 = %d): %d"%(k[0],k[1],k[2],v))
