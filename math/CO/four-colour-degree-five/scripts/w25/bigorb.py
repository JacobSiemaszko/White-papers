# For one vertex case: sigma-orbits with type strings and Q, and how omega links them (number of colourings of orbit i sent to orbit k).
import sys
from arcs import *
from collections import Counter, defaultdict
code={'A':'a','B':'b','C':'c','G0':'0','G1':'1','G2':'2'}
line=sys.argv[1]; v=int(sys.argv[2])
d=D5(line,v); seen={}; orbs=[]
for c0 in d.cols:
    if c0 in seen: continue
    orb=[]; c=c0
    while c not in seen: seen[c]=len(orbs); orb.append(c); c=sigma(d,c)
    orbs.append(orb)
typ={c:d.typ(c) for c in d.cols}
link=defaultdict(Counter); fixed=Counter()
for c in d.cols:
    w=omega(d,c)
    if w==c: fixed[seen[c]]+=1
    else: link[seen[c]][seen[w]]+=1
# components of the orbit graph
par=list(range(len(orbs)))
def f(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
for i in link:
    for k in link[i]: par[f(i)]=f(k)
comp=defaultdict(list)
for i in range(len(orbs)): comp[f(i)].append(i)
print('colourings',len(d.cols),'sigma-orbits',len(orbs),'orbits of <sigma,omega>',len(comp))
for ks in comp.values():
    Q=[(3*sum(typ[c][0]=='G' for c in orbs[k])-sum(typ[c][0]!='G' for c in orbs[k]))//5 for k in ks]
    if min(Q)>=0 and '-all' not in sys.argv: continue
    print(' big orbit with',len(ks),'sigma-orbits, total Q',sum(Q))
    for k,q in sorted(zip(ks,Q),key=lambda t:t[1]):
        s=''.join(code[typ[c]] for c in orbs[k])
        cnt=Counter(s); J=sum(1 for i,c in enumerate(orbs[k]) if typ[c][0]=='G' and typ[orbs[k][(i+1)%len(s)]][0]=='G')
        Fm=sum(1 for i,c in enumerate(orbs[k]) if (typ[c][0]=='G')!=(typ[orbs[k][(i+1)%len(s)]][0]=='G')); Rr=len(s)-J-Fm
        print('   orbit %3d len %3d Q %+3d  W %+3d J %2d  %s'%(k,len(s),q,(Fm-Rr-2*J)//5,J,s if len(s)<=60 else s[:57]+'...'))
        print('        omega: fixed %d, links %s'%(fixed[k],dict(link[k])))
