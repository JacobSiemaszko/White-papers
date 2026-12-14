# For every locked run along sigma: longest window of consecutive locked colourings whose omega-images are ALL locked.
# usage: plantri -m5 -a N | python3 omwin.py
import sys
sys.path.insert(0,'/home/claude/w25')
from arcs import D5, sigma, sigma_inv, omega
from collections import Counter
hist=Counter(); best=(0,None); cases=0; nlocked=0; omlocked=0
for line in sys.stdin:
    parts=line.split(); n=int(parts[0]); rots=parts[1].split(',')
    for v in range(n):
        if len(rots[v])!=5: continue
        d=D5(line,v); cases+=1
        typ={c:d.typ(c) for c in d.cols}
        lock={c for c in d.cols if typ[c]=='C'}
        if not lock: continue
        ok={c for c in lock if typ[omega(d,c)]=='C'}      # locked with locked omega-image
        nlocked+=len(lock); omlocked+=len(ok)
        seen=set()
        for c in ok:
            if c in seen: continue
            # walk backwards to the start of the window
            s=c; steps=0
            while True:
                p=sigma_inv(d,s)
                if p in ok and p!=c: s=p; steps+=1
                else: break
                if steps>len(d.cols): break
            L=0; x=s
            while x in ok and x not in seen: seen.add(x); L+=1; x=sigma(d,x)
            hist[L]+=1
            if L>best[0]: best=(L,(n,v,line.strip()))
print("cases",cases,"locked",nlocked,"locked with locked omega-image",omlocked)
print("window lengths (consecutive locked colourings with locked omega-images):",sorted(hist.items()))
print("longest:",best)
