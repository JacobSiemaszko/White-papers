import sys
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4'); sys.path.insert(0,'/home/claude/w23'); sys.path.insert(0,'/home/claude/w24'); sys.path.insert(0,'/home/claude/w20')
from orbits import D5
from dessin import omega
from gclass import UF
from collections import Counter, defaultdict
line="17 bcdef,afghic,abijd,acjke,adklf,aelmgb,bfmnh,bgnoi,bhopjc,cipkd,djple,ekpqmf,flqng,gmqoh,hnqpi,ioqlkj,lponm"; v=3
d=D5(line,v); idx=d.index; n=len(d.cols); sig=[0]*n; om=[0]*n; typ=[d.typ(c) for c in d.cols]
for ci,c in enumerate(d.cols):
    kind,j,sing,x=d.info(c); act=(j+1)%5 if kind=='B' else j
    sig[ci]=idx[d.move(c,act)[0]]; om[ci]=idx[omega(d,c)]
# sigma orbits
orb=[-1]*n; orbs=[]
for s in range(n):
    if orb[s]>=0: continue
    o=[]; c=s
    while orb[c]<0: orb[c]=len(orbs); o.append(c); c=sig[c]
    orbs.append(o)
code={'A':'a','B':'b','C':'c','G0':'0','G1':'1','G2':'2'}
U=UF(len(orbs))
for i in range(n): U.u(orb[i],orb[om[i]])
comp=defaultdict(list)
for k in range(len(orbs)): comp[U.f(k)].append(k)
print('colourings',n,'sigma orbits',len(orbs),'omega orbits',len(comp))
for ks in comp.values():
    g=sum(typ[c][0]=='G' for k in ks for c in orbs[k]); b=sum(len(orbs[k]) for k in ks)-g
    print(' omega orbit: sigma orbits',len(ks),'good',g,'bad',b)
    for k in ks:
        o=orbs[k]; s=''.join(code[typ[c]] for c in o)
        links=Counter(orb[om[c]] for c in o if om[c]!=c)
        fixed=sum(om[c]==c for c in o)
        im=''.join(code[typ[om[c]]] for c in o)
        print('   orbit %2d len %2d  %s'%(k,len(o),s))
        print('      omega image types  %s   fixed by omega: %d   linked sigma orbits: %s'%(im,fixed,dict(links)))
