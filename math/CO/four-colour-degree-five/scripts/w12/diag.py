# Diagnose the matching deficit: per Kempe class of colourings of D, compare tokens 2*Cd with slots 2*G0+G1,
# and describe unreached slots / unmatched deeply locked colourings in the one-step network.
import sys; sys.path.insert(0,'/home/claude/w4')
from lib import *
from hall import slots, variants
from collections import Counter
def kclasses(m,N,cols):
    idx={c:i for i,c in enumerate(cols)}; par=list(range(len(cols)))
    def find(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for c in cols:
        for p in range(4):
            for q in range(p+1,4):
                seen=set()
                for x in range(m):
                    if c[x] in (p,q) and x not in seen:
                        K=comp(N,c,x,p,q); seen|=K
                        c2=canon(flip(c,K,p,q)); a,b=find(idx[c]),find(idx[c2])
                        if a!=b: par[a]=b
    return [find(i) for i in range(len(cols))]
tot=Counter()
for nn in sys.argv[1:]:
    for line,(n,rot) in graphs(['-m5','-a',nn]):
        for v in range(n):
            if len(rot[v])!=5: continue
            m,N,keep=disc(n,rot,v); D=Disc(m,N); cols=colourings(m,N)
            typ=[D.typ(c) for c in cols]
            if 'Cd' not in typ: continue
            cl=kclasses(m,N,cols); tot['cases']+=1
            per={}
            for t,k in zip(typ,cl): per.setdefault(k,Counter())[t]+=1
            tot['classes']+=len(per)
            for k,ct in per.items():
                cd=ct['Cd']; g0=ct['G00c']+ct['G00i']; g1=ct['G01']+ct['G10']
                if cd==0: continue
                tot['classes_with_deep']+=1
                if 2*cd>2*g0+g1: tot['class_D_fail']+=1; 
                if 2*cd==2*g0+g1: tot['class_D_tight']+=1
                if g0+g1+ct['G11']==0: tot['class_no_good']+=1
    print(nn,dict(tot),flush=True)
