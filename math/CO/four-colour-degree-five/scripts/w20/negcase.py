import sys, itertools
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4')
from orbits import D5
from lib import canon
from classorb import orbits_of, kempe_classes, pattern
from runs import chains
from collections import Counter
lines=[l for l in open('neg21.txt') if l.startswith('CASE')]
for ln in lines:
    _,v,rest=ln.split(' ',2); v=int(v); line=rest.strip()
    d=D5(line,v); typ={c:d.typ(c) for c in d.cols}
    nb={c:[d.move(c,i)[0] for i in d.info(c)[2]] for c in d.cols}
    cls=kempe_classes(d); print('case v=%d colourings %d Kempe classes %s'%(v,len(d.cols),[len(k) for k in cls]))
    orbs=orbits_of(d,d.cols,nb); where={}
    for oi,o in enumerate(orbs):
        for c in o: where[c]=oi
    info=[]
    for oi,o in enumerate(orbs):
        p=pattern(d,o,typ); g=sum(ch in '012' for ch in p); b=len(p)-g; info.append((g,b,p))
    tot=sum((3*g-b) for g,b,p in info)/5
    print(' orbits:',len(orbs),' total (3g-b)/5 =',tot)
    for oi,(g,b,p) in enumerate(info):
        if (3*g-b)!=0 or len(p)>8: print('   o%d good %d bad %d val %+.1f  %s'%(oi,g,b,(3*g-b)/5,p if len(p)<=60 else p[:60]+'...'))
    cnt=Counter(p for g,b,p in info if (3*g-b)==0 and len(p)<=8); print('   zero short orbits:',dict(cnt))
    # links from the negative orbit by single interior swaps
    neg=[oi for oi,(g,b,p) in enumerate(info) if g>0 and b>3*g]
    for oi in neg:
        link=Counter()
        for c in orbs[oi]:
            for (k,l),K in chains(d,c):
                l2=list(c)
                for x in K: l2[x]=k+l-l2[x]
                c2=canon(tuple(l2)); link[(where[c2], typ[c][0], typ[c2])]+=1
        agg=Counter()
        for (o2,t1,t2),n_ in link.items(): agg[o2]+=n_
        print('   links of negative orbit o%d to orbits (orbit: number of swaps):'%oi, sorted(agg.items()))
