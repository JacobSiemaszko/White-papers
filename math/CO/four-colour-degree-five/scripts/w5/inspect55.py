import numpy as np, itertools
from annlp import *
KO,KI=5,5
psis,X,n=build(KO,KI)
x=np.load('sol55.npy'); nv=X[0]@x
print('support size of n(psi):',int((nv>1e-9).sum()),' total',nv.sum())
def typ5(legs):
    c=ringcols(legs)
    if c[-1]!=0: return 'open'
    k=len(set(c[:-1]))
    if k==3:
        u=[t for t in range(5) if c[(t+1)%5]==c[(t+3)%5] and c[(t+2)%5]==c[(t+4)%5]][0]; return 'P%d'%u
    j=[t for t in range(5) if c[(t-1)%5]==c[(t+1)%5]][0]; return 'B%d'%j
from collections import defaultdict
tab=defaultdict(float)
for p,v in zip(psis,nv):
    if v>1e-9: tab[(typ5(p[:5]),typ5(p[5:]))]+=v
outs=['P%d'%u for u in range(5)]+['B%d'%j for j in range(5)]+['open']
print('joint weight table rows=outer type, cols=inner type (x1000)')
print('      '+' '.join('%5s'%o for o in outs))
for a in outs:
    print('%5s '%a+' '.join('%5.0f'%(1000*tab[(a,b)]) for b in outs))
