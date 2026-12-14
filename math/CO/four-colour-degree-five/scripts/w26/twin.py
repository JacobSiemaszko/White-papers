# For locked colourings c (type C) and e = omega(c): type of e; for each free move e -> g: is the other move of g a jump?
# Split by: c on an orbit with negative winding / c deeply locked on other orbits / other locked.
import sys
sys.path.insert(0,'/home/claude/w25'); sys.path.insert(0,'/home/claude/w24')
from arcs import *
from collections import Counter
def analyse(line,v,tot):
    d=D5(line,v); idx=d.index; n=len(d.cols)
    sg=[0]*n; om=[0]*n; inv=[0]*n; kind=[None]*n
    for i,c in enumerate(d.cols):
        kind[i]=d.info(c)[0]; sg[i]=idx[sigma(d,c)]; om[i]=idx[omega(d,c)]
    for i in range(n): inv[sg[i]]=i
    orb=[-1]*n; Q=[]
    for s in range(n):
        if orb[s]>=0: continue
        o=[]; c=s
        while orb[c]<0: orb[c]=len(Q); o.append(c); c=sg[c]
        g=sum(kind[x]=='P' for x in o); Q.append((3*g-(len(o)-g))//5)
    def typ(i):
        if kind[i]=='P': return 'G'
        return 'CBA'[(kind[sg[i]]=='P')+(kind[inv[i]]=='P')]
    for i in range(n):
        if typ(i)!='C': continue
        deep=(typ(sg[i])=='C' and typ(inv[i])=='C')
        grp='neg' if Q[orb[i]]<0 else ('deep' if deep else 'other')
        e=om[i]; te=typ(e)
        tot[(grp,'omega -> '+('fixed' if e==i else te))]+=1
        if e!=i and te in 'AB':
            for g,other in ((sg[e],sg[sg[e]]),(inv[e],inv[inv[e]])):
                if kind[g]=='P':
                    tot[(grp,'free move of omega(c): other move of g is a '+('jump' if kind[other]=='P' else 'step to bad'))]+=1
tot=Counter()
for ln in sys.stdin:
    ln=ln.strip()
    if not ln: continue
    rot=ln.split()[1].split(',')
    for v in range(len(rot)):
        if len(rot[v])==5: analyse(ln,v,tot)
for k,v in sorted(tot.items()): print(k,v)
