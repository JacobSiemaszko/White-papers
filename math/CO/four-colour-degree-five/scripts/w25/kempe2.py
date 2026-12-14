# Kempe's double swap in the arc picture.  For a locked colouring c (both particle moves lead to bad colourings):
#   shared = common edges of alpha_P and alpha_Q (they are x-edges).
# Claims tested: shared empty  <=>  sigma^2(c) = sigma^-2(c) is good (fan orbit);  the simultaneous double swap is proper iff shared is empty and its
# monochromatic edges are exactly the shared edges.
import sys
from arcs import *
from collections import Counter
def run(lines,tot):
    for ln in lines:
        ln=ln.strip()
        if not ln: continue
        rot=ln.split()[1].split(',')
        for v in range(len(rot)):
            if len(rot[v])!=5: continue
            d=D5(ln,v)
            for c in d.cols:
                kind,j,sing,x=d.info(c)
                if kind!='B': continue
                s1=sigma(d,c); t1=sigma_inv(d,c)
                if d.info(s1)[0]!='B' or d.info(t1)[0]!='B': continue
                A=arcs(d,c); sh=set(A['aP'])&set(A['aQ'])
                tot['locked']+=1
                s2=sigma(d,s1); t2=sigma_inv(d,t1)
                fan=(d.info(s2)[0]=='P' and s2==t2)
                # simultaneous double swap
                S1=side(d,A['aP'],(A['P'])%5) if False else None
                # pocket of P's move: the ring vertex between leg P and its end leg
                P,Q=A['P'],A['Q']; eP,eQ=A['eP'],A['eQ']
                vP=P if eP==(P-1)%5 else (P+1)%5; vQ=Q if eQ==(Q-1)%5 else (Q+1)%5
                S1=side(d,A['aP'],vP); S2=side(d,A['aQ'],vQ)
                l=list(c)
                for u in S1: l[u]^=(x^A['y'])
                for u in S2: l[u]^=(x^A['z'])
                mono={(u,w) for u in range(d.m) for w in d.N[u] if u<w and l[u]==l[w]}
                tot['mono==shared']+= (mono==sh)
                tot['disjoint']+= (not sh); tot['fan']+=fan; tot['disjoint&fan']+=(fan and not sh)
                tot['fwd repairable (s2 good)']+=(d.info(s2)[0]=='P'); tot['fwd rep & disjoint']+=(d.info(s2)[0]=='P' and not sh)
                tot['shared=%d'%len(sh)]+=1
if __name__=="__main__":
    tot=Counter(); run(sys.stdin,tot)
    for k,v in sorted(tot.items()): print(k,v)
