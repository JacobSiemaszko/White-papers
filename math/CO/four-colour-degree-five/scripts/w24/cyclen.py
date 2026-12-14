# Cycle lengths of sigma, omega*sigma and of the commutator-like words, to look for relations between the two generators.
import sys
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4'); sys.path.insert(0,'/home/claude/w23'); sys.path.insert(0,'/home/claude/w24')
from orbits import D5
from dessin import omega, cycles
from collections import Counter
hs=Counter(); ho=Counter(); hc=Counter()
for ln in sys.stdin:
    ln=ln.strip()
    if not ln: continue
    rot=ln.split()[1].split(',')
    for v in range(len(rot)):
        if len(rot[v])!=5: continue
        d=D5(ln,v); idx=d.index; n=len(d.cols); sig=[0]*n; om=[0]*n
        for ci,c in enumerate(d.cols):
            kind,j,sing,x=d.info(c); act=(j+1)%5 if kind=='B' else j
            sig[ci]=idx[d.move(c,act)[0]]; om[ci]=idx[omega(d,c)]
        inv=[0]*n
        for i in range(n): inv[sig[i]]=i
        os_=[om[sig[i]] for i in range(n)]
        com=[om[inv[om[sig[i]]]] for i in range(n)]      # omega sigma^-1 omega sigma
        for L in cycles(sig,range(n)): hs[L]+=1
        for L in cycles(os_,range(n)): ho[L]+=1
        for L in cycles(com,range(n)): hc[L]+=1
print('sigma        :',sorted(hs.items()))
print('omega sigma  :',sorted(ho.items()))
print('commutator   :',sorted(hc.items()))
