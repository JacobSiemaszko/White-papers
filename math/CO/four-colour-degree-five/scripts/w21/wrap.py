# Wrapping number of a colouring: H(c) = sum over the triangles of D of the orientation sign of the colour triple (labelled colourings).
# Exact integer change of H under each particle move, by kind of move (free / rotation / jump), displacement and role.
import sys, subprocess
sys.path.insert(0,'/home/claude/w16')
from heawood import DD
from collections import Counter
tab=Counter(); rng=Counter()
for args in sys.argv[1:]:
    out=subprocess.run(['/home/claude/bin_plantri']+args.split(),capture_output=True,text=True).stdout
    for line in out.splitlines():
        parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
        for v in range(n):
            if len(rot[v])!=5: continue
            d=DD(line,v)
            for c in d.cols:
                L=d.legs(c); x=max(set(L),key=L.count); sing=[i for i in range(5) if L[i]!=x]
                good=((sing[1]-sing[0])%5) in (1,4); H=d.H(c); rng[('good' if good else 'bad',H)]+=1
                for i in sing:
                    c2,leg,S=d.move(c,i); L2=d.legs(c2); sing2=[k for k in range(5) if L2[k]!=x]; good2=((sing2[1]-sing2[0])%5) in (1,4)
                    delta=(leg-i)%5; delta=delta if delta<=2 else delta-5
                    kind='jump' if (good and good2) else ('rotation' if (not good and not good2) else ('free b->g' if good2 else 'free g->b'))
                    sc=L[i]; role=1 if (x,sc,x^sc) in ((1,2,3),(2,3,1),(3,1,2)) else -1
                    tab[(kind,role*delta,d.H(c2)-H)]+=1
print('exact change of H by (kind, role*displacement): counts')
for k,vv in sorted(tab.items()): print('  ',k,vv)
print('values of H: good', sorted((h,c) for (g,h),c in rng.items() if g=='good'))
print('values of H: bad ', sorted((h,c) for (g,h),c in rng.items() if g=='bad'))
