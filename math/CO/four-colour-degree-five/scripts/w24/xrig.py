# Along sigma: how long can a run of consecutive locked colourings be when every one of them is X-rigid
# (no chain of an X pair inside D, i.e. the path gamma passes through every triangle)?
import sys
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4'); sys.path.insert(0,'/home/claude/w23'); sys.path.insert(0,'/home/claude/w24')
from orbits import D5
from feat import inner_count
from collections import Counter
hist=Counter(); tot=Counter(); best=(0,None)
for ln in sys.stdin:
    ln=ln.strip()
    if not ln: continue
    rot=ln.split()[1].split(',')
    for v in range(len(rot)):
        if len(rot[v])!=5: continue
        d=D5(ln,v); idx=d.index; n=len(d.cols); sig=[0]*n; lockrig=[False]*n; locked=[False]*n
        for ci,c in enumerate(d.cols):
            kind,j,sing,x=d.info(c); act=(j+1)%5 if kind=='B' else j
            c2,_=d.move(c,act); sig[ci]=idx[c2]
            if kind=='B':
                c3,_=d.move(c,(j+3)%5)
                if d.info(c2)[0]=='B' and d.info(c3)[0]=='B':
                    locked[ci]=True; s,t,u,w=c[j],c[(j+1)%5],c[(j+2)%5],c[(j+3)%5]
                    if inner_count(d,c,s,t)==0 and inner_count(d,c,u,w)==0: lockrig[ci]=True
        tot['locked']+=sum(locked); tot['locked and X-rigid']+=sum(lockrig)
        seen=[False]*n
        for s0 in range(n):
            if seen[s0]: continue
            orb=[]; c=s0
            while not seen[c]: seen[c]=True; orb.append(c); c=sig[c]
            flags=[lockrig[c] for c in orb]
            if all(flags): tot['WHOLE ORBIT locked and X-rigid']+=1; continue
            k=flags.index(False); fl=flags[k:]+flags[:k]; run=0
            for f in fl:
                if f: run+=1
                else:
                    if run: hist[run]+=1
                    if run>best[0]: best=(run,(ln,v))
                    run=0
            if run: hist[run]+=1
print(dict(tot)); print('runs of consecutive X-rigid locked colourings:',sorted(hist.items())); print('longest',best)
