# zeta(c) = 0 if H(c) = +-1 mod 8, 1 if H(c) = +-3 mod 8.  Claim: flips exactly at rotation steps; unchanged by free moves, jumps
# and by Kempe swaps of interior chains (closed dual cycles).
import sys, subprocess
from collections import Counter
from heawood import DD
def zeta(d,c):
    h=d.H(c)%8; return 0 if h in (1,7) else 1
out=subprocess.run(['/home/claude/bin_plantri']+sys.argv[1:],capture_output=True,text=True).stdout
tab=Counter(); cyc=Counter(); bycls=Counter()
for line in out.splitlines():
    parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
    for v in range(n):
        if len(rot[v])!=5: continue
        d=DD(line,v)
        for c in d.cols:
            L=d.legs(c); x=max(set(L),key=L.count); sing=[i for i in range(5) if L[i]!=x]
            good=((sing[1]-sing[0])%5) in (1,4); bycls[('good' if good else 'bad',zeta(d,c))]+=1
            for i in sing:
                c2,leg,S=d.move(c,i); L2=d.legs(c2); s2=[k for k in range(5) if L2[k]!=x]; good2=((s2[1]-s2[0])%5) in (1,4)
                kind='gg' if (good and good2) else ('bb' if (not good and not good2) else 'gb')
                tab[(kind,zeta(d,c)!=zeta(d,c2))]+=1
            # interior chain swaps: every chain of every split not touching the ring
            for t in (1,2,3):
                seen=set()
                for s0 in range(5,d.m):
                    if s0 in seen: continue
                    comp={s0}; st=[s0]
                    while st:
                        u=st.pop()
                        for w in d.N[u]:
                            if w not in comp and (c[w]==c[u] or c[w]==c[u]^t): comp.add(w); st.append(w)
                    seen|=comp
                    if any(u<5 for u in comp): continue
                    l=list(c)
                    for u in comp: l[u]^=t
                    cyc[zeta(d,c)!=zeta(d,tuple(l))]+=1
print(sys.argv[1:],"moves (kind, zeta flips):",dict(tab))
print("   interior chain swaps (zeta flips?):",dict(cyc),"  counts by (kind, zeta):",dict(bycls))
