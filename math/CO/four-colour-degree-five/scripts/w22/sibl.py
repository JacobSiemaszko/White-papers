# Sibling-averaged laws.  sigma = forward particle move; d(c) = its displacement (+1 free, -1 rotation, +3 jump).
# fR, fR' = swaps of the two ring chains of the X split (= swap all inner chains of the X pair with / without the marked colour).
# For every sigma-orbit O:  S0 = sum d(c),  SR = sum d(fR c),  SR' = sum d(fR' c),  SRR' = sum d(fR fR' c).
# Tests:  L1: S0+SR+SR'+SRR' >= 0;  L2: S0+SR >= 0;  L3: S0+SR' >= 0;  L4: S0+SRR' >= 0.
import sys
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4'); sys.path.insert(0,'/home/claude/w23')
from orbits import D5
from gsub import roles
from gclass import chains_of_pair, swap
from collections import Counter
def analyse(line,v,tot,ex):
    d=D5(line,v); idx=d.index; n=len(d.cols); sig=[0]*n; dd=[0]*n; fR=[0]*n; fRp=[0]*n
    for ci,c in enumerate(d.cols):
        kind,j,sing,x=d.info(c)
        act=(j+1)%5 if kind=='B' else j
        c2,leg=d.move(c,act); k2=d.info(c2)[0]; sig[ci]=idx[c2]
        if kind=='B': dd[ci]=1 if k2=='P' else -1
        else: dd[ci]=1 if k2=='B' else 3
        disp=(leg-act)%5
        exp={(1,):1}  # sanity on displacement: +1 -> 1, -1 -> 4, jump -> 3
        if (dd[ci]==1 and disp!=1) or (dd[ci]==-1 and disp!=4) or (dd[ci]==3 and disp!=3): tot['DISPLACEMENT MISMATCH']+=1
        rp=roles(d,c)[1]
        for nm,arr in (('Xm',fR),('Xo',fRp)):
            k,l=rp[nm]; inner=[K for K in chains_of_pair(d,c,k,l) if min(K)>4]
            arr[ci]=idx[swap(c,set().union(*inner),k,l)] if inner else ci
    if sorted(sig)!=list(range(n)): tot['SIGMA NOT A BIJECTION']+=1
    seen=[False]*n
    for s in range(n):
        if seen[s]: continue
        orb=[]; c=s
        while not seen[c]: seen[c]=True; orb.append(c); c=sig[c]
        S0=sum(dd[c] for c in orb); SR=sum(dd[fR[c]] for c in orb); SRp=sum(dd[fRp[c]] for c in orb); SRR=sum(dd[fR[fRp[c]]] for c in orb)
        tot['orbits']+=1
        if S0<0: tot['orbit law fails']+=1
        if S0+SR+SRp+SRR<0: tot['L1 fails']+=1; ex.setdefault('L1',(line,v,len(orb),S0,SR,SRp,SRR))
        if S0+SR<0: tot['L2 fails']+=1
        if S0+SRp<0: tot['L3 fails']+=1
        if S0+SRR<0: tot['L4 fails']+=1
        if S0<0:
            tot['neg: S0=%d SR=%d SRp=%d SRR=%d len=%d'%(S0,SR,SRp,SRR,len(orb))]+=1
if __name__=="__main__":
    tot=Counter(); ex={}
    for ln in sys.stdin:
        ln=ln.strip()
        if not ln: continue
        rot=ln.split()[1].split(',')
        for v in range(len(rot)):
            if len(rot[v])==5: analyse(ln,v,tot,ex)
    for k,v in sorted(tot.items()): print('  ',k,v)
    for k,v in ex.items(): print('  example',k,v)
