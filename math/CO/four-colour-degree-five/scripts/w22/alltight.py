# For every case that has a Kempe class with bad = 3*good: orbit structure of EVERY such class.
# input: CASE lines from klock4c (verbose 3).  Reports whether each orbit of a tight class is tight on its own and has no jumps.
import sys
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4'); sys.path.insert(0,'/home/claude/w20')
from orbits import D5
from classorb import kempe_classes, orbits_of, pattern
from collections import Counter
ntight=0; allorbt=0; pats=Counter(); sizes=Counter(); bad_examples=[]; ismax=0; cases=0
for ln in open(sys.argv[1]):
    if not ln.startswith('CASE'): continue
    cases+=1
    _,v,rest=ln.split(' ',2); v=int(v); line=rest.strip()
    d=D5(line,v); typ={c:d.typ(c) for c in d.cols}
    nb={c:[d.move(c,i)[0] for i in d.info(c)[2]] for c in d.cols}
    cls=kempe_classes(d); mx=max(len(k) for k in cls)
    for members in cls:
        good=sum(typ[c][0]=='G' for c in members); bad=len(members)-good
        if bad!=3*good: continue
        ntight+=1; sizes[len(members)]+=1
        if len(members)==mx: ismax+=1
        orbs=orbits_of(d,members,nb); ok=True
        for o in orbs:
            p=pattern(d,o,typ); g=sum(ch in '012' for ch in p); b=len(p)-g
            jumps=(p.count('1')+2*p.count('2'))//2
            pats[p]+=1
            if b!=3*g or jumps: ok=False
        if ok: allorbt+=1
        else: bad_examples.append((line,v,len(members)))
print('cases',cases,'tight classes',ntight,'of which a largest class of its case',ismax,'| all orbits tight and jump-free:',allorbt)
print('sizes',sorted(sizes.items()))
for p,c in sorted(pats.items(),key=lambda t:(len(t[0]),t[0])): print('   x%d  %s'%(c,p if len(p)<=80 else p[:80]+'... (len %d)'%len(p)))
for e in bad_examples[:5]: print('NOT ORBITWISE TIGHT',e)
