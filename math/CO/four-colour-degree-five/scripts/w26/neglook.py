# One vertex case: for a chosen sigma-orbit print each colouring with class, level, type, number of interior X-chains, and where omega sends it.
import sys
sys.path.insert(0,'/home/claude/w25'); sys.path.insert(0,'/home/claude/w24')
from arcs import *
from omcheck_lib import xchains
code={'A':'a','B':'b','C':'c','G0':'0','G1':'1','G2':'2'}
line=sys.argv[1]; v=int(sys.argv[2]); which=int(sys.argv[3])
d=D5(line,v); seen={}; orbs=[]
for c0 in d.cols:
    if c0 in seen: continue
    orb=[]; c=c0
    while c not in seen: seen[c]=(len(orbs),len(orb)); orb.append(c); c=sigma(d,c)
    orbs.append(orb)
typ={c:d.typ(c) for c in d.cols}
def Q(o): 
    g=sum(typ[c][0]=='G' for c in o); return (3*g-(len(o)-g))//5
orb=orbs[which]; s=''.join(code[typ[c]] for c in orb); print('orbit',which,'len',len(orb),'Q',Q(orb),s)
h=0
for k,c in enumerate(orb):
    kind,j,sing,x=d.info(c); w=omega(d,c); oj,pj=seen[w]
    comp,nk=xchains(d,c,x); inner=nk-len({comp[i] for i in range(5)})
    A=arcs(d,c); sh=len(set(A['aP'])&set(A['aQ']))
    print('  %2d %s %s%d lev %3d  Xin %d  common %d   omega -> orbit %2d (Q %+d) pos %2d type %s%s'%(k,s[k],kind,j,h,inner,sh,oj,Q(orbs[oj]),pj,code[typ[w]],'  (fixed)' if w==c else ''))
    nx=orb[(k+1)%len(orb)]; kn=d.info(nx)[0]
    h+= (1 if kind!=kn else (-1 if kind=='B' else 3))
