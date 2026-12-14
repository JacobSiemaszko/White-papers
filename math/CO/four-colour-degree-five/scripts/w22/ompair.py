# Types of c and omega(c).  Bad colouring: bits (free towards n_{j+2} side?, free towards n_{j+3} side?) for the particles at legs j+1 and j+3.
# Good colouring: bits (move of particle at leg u is a step to bad?, same for leg u-1); 0 = jump.
import sys
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4'); sys.path.insert(0,'/home/claude/w23'); sys.path.insert(0,'/home/claude/w24')
from orbits import D5
from dessin import omega
from collections import Counter
def bits(d,c):
    kind,j,sing,x=d.info(c)
    la,lb=((j+1)%5,(j+3)%5) if kind=='B' else (j,(j-1)%5)
    r=[]
    for i in (la,lb):
        c2,leg=d.move(c,i); r.append(d.info(c2)[0])
    return kind,(tuple(int(t=='P') for t in r) if kind=='B' else tuple(int(t=='B') for t in r))
tab=Counter(); fixed=Counter()
for ln in sys.stdin:
    ln=ln.strip()
    if not ln: continue
    rot=ln.split()[1].split(',')
    for v in range(len(rot)):
        if len(rot[v])!=5: continue
        d=D5(ln,v)
        for c in d.cols:
            c2=omega(d,c); k,b=bits(d,c); k2,b2=bits(d,c2)
            assert k==k2
            if c2==c: fixed[(k,b)]+=1
            else: tab[(k,b,b2)]+=1
print('fixed by omega:',dict(sorted(fixed.items())))
for k in 'BP':
    print(k)
    for b in ((0,0),(0,1),(1,0),(1,1)):
        print('   ',b,' -> ',{b2:tab[(k,b,b2)] for b2 in ((0,0),(0,1),(1,0),(1,1))})
