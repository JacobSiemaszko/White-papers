import sys, subprocess
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4')
from orbits import D5
from classorb import orbits_of, pattern
from collections import Counter
out=subprocess.run(['/home/claude/bin_plantri']+sys.argv[1].split(),capture_output=True,text=True).stdout
for line in out.splitlines():
    parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
    for v in range(n):
        if len(rot[v])!=5: continue
        d=D5(line,v); typ={c:d.typ(c) for c in d.cols}
        good=sum(typ[c][0]=='G' for c in d.cols); bad=len(d.cols)-good
        if bad!=3*good: continue
        nb={c:[d.move(c,i)[0] for i in d.info(c)[2]] for c in d.cols}
        orbs=orbits_of(d,d.cols,nb); ps=Counter(pattern(d,o,typ) for o in orbs)
        print('TIGHT n=%d v=%d good=%d bad=%d degrees of ring: %s'%(n,v,good,bad,[len(rot[ord(ch)-97]) for ch in rot[v]]))
        for p,cnt in sorted(ps.items()):
            g=sum(ch in '012' for ch in p); b=len(p)-g
            print('   x%d  len %d good %d bad %d  (3g-b)/5=%+.1f  %s'%(cnt,len(p),g,b,(3*g-b)/5,p))
