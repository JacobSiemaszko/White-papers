# Search for a Z_2 function on colourings that flips exactly at rotation steps (bad<->bad). Features: numbers of interior 2-coloured
# cycles in the three dual systems (rho = yz, the pair sigma/tau = xy, xz), computed in the primal as numbers of chains not touching... etc.
import sys, subprocess, itertools
from orbits import D5
import numpy as np
def feats(d,c):
    L=d.legs(c); x=max(set(L),key=L.count)
    # primal splits: for dual colour t the split pairs {k, k^t}; boundary system = the two colours != t
    res=[]
    for t in (1,2,3):
        # chains of split t
        seen=[-1]*d.m; nch=0; ring_ch=0
        for s in range(d.m):
            if seen[s]>=0: continue
            st=[s]; seen[s]=nch; touches=False
            while st:
                u=st.pop()
                if u<5: touches=True
                for w in d.N[u]:
                    if seen[w]<0 and (c[w]==c[u] or c[w]==c[u]^t): seen[w]=nch; st.append(w)
            nch+=1; ring_ch+=touches
        res.append((t==x, nch, ring_ch))
    rho=[r for r in res if r[0]][0]; others=[r for r in res if not r[0]]
    # features: chains in the x-split (system yz), total chains in the other two splits, ring-touching chain counts
    return [rho[1], others[0][1]+others[1][1], rho[2], others[0][2]+others[1][2]]
def run(line,v):
    d=D5(line,v); rows=[]; rhs=[]
    idx={c:i for i,c in enumerate(d.cols)}
    F={c:feats(d,c) for c in d.cols}
    for c in d.cols:
        k,j,sing,x=d.info(c)
        for i in sing:
            c2,_=d.move(c,i); k2=d.info(c2)[0]
            typ='bb' if (k=='B' and k2=='B') else ('gg' if (k=='P' and k2=='P') else 'gb')
            rows.append([ (F[c][t]+F[c2][t])%2 for t in range(4)]+[typ])
    return rows
if __name__=="__main__":
    out=subprocess.run(['/home/claude/bin_plantri']+sys.argv[1:],capture_output=True,text=True).stdout
    from collections import Counter
    cnt=Counter()
    for line in out.splitlines():
        parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
        for v in range(n):
            if len(rot[v])!=5: continue
            for r in run(line,v): cnt[tuple(r)]+=1
    for k,v in sorted(cnt.items(),key=lambda kv:(kv[0][4],kv[0])): print(k,v)
