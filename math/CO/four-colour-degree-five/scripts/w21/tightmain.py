# Orbit structure of the LARGEST Kempe class in the given cases (cases where that class has bad = 3*good).
import sys
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4'); sys.path.insert(0,'/home/claude/w20')
from orbits import D5
from classorb import kempe_classes, orbits_of, pattern
from collections import Counter
for ln in open(sys.argv[1]):
    if not ln.startswith('CASE'): continue
    _,v,rest=ln.split(' ',2); v=int(v); line=rest.strip(); parts=line.split(); rot=parts[1].split(',')
    d=D5(line,v); typ={c:d.typ(c) for c in d.cols}
    nb={c:[d.move(c,i)[0] for i in d.info(c)[2]] for c in d.cols}
    cls=kempe_classes(d); cls.sort(key=len,reverse=True); main=cls[0]
    good=sum(typ[c][0]=='G' for c in main); bad=len(main)-good
    orbs=orbits_of(d,main,nb); ps=Counter(pattern(d,o,typ) for o in orbs)
    print('n=%s v=%d classes=%s main: good=%d bad=%d ring degrees %s'%(parts[0],v,[len(k) for k in cls],good,bad,[len(rot[ord(ch)-97]) for ch in rot[v]]))
    for p,cnt in sorted(ps.items(),key=lambda t:-len(t[0])):
        g=sum(ch in '012' for ch in p); b=len(p)-g
        print('    x%d len %d val %+.1f  %s'%(cnt,len(p),(3*g-b)/5,p if len(p)<=70 else p[:70]+'...'))
