# Look at the longest stretch of consecutive locked colourings whose omega-images are all locked, in one map.
import sys
sys.path.insert(0,'/home/claude/w25')
from arcs import D5, sigma, sigma_inv, omega, arcs, side
from collections import deque
line=sys.argv[1]+" "+sys.argv[2]; v=int(sys.argv[3])
d=D5(line,v); typ={c:d.typ(c) for c in d.cols}; m=d.m
rots=sys.argv[2].split(','); n=int(sys.argv[1])
ring=[ord(ch)-97 for ch in rots[v]]
print("colourings",len(d.cols),{t:list(typ.values()).count(t) for t in sorted(set(typ.values()))}," ring degrees in T:",[len(rots[u]) for u in ring]," interior degrees:",sorted(len(rots[u]) for u in range(n) if u!=v and u not in ring))
ok={c for c in d.cols if typ[c]=='C' and typ[omega(d,c)]=='C'}
def comps(c,cols):
    seen=set(); out=[]
    for x in range(m):
        if x in seen or c[x] not in cols: continue
        K={x}; st=[x]
        while st:
            y=st.pop()
            for z in d.N[y]:
                if z not in K and c[z] in cols: K.add(z); st.append(z)
        seen|=K; out.append(K)
    return out
def depth(c):   # escape depth: fewest applications of sigma, sigma^-1, omega to reach a colouring that is not locked
    seen={c}; q=deque([(c,0)])
    while q:
        x,dd=q.popleft()
        if typ[x]!='C': return dd
        for y in (sigma(d,x),sigma_inv(d,x),omega(d,x)):
            if y not in seen: seen.add(y); q.append((y,dd+1))
    return -1
best=[]; seen=set()
for c in ok:
    if c in seen: continue
    s=c
    while sigma_inv(d,s) in ok and sigma_inv(d,s)!=c: s=sigma_inv(d,s)
    w=[]; x=s
    while x in ok and x not in seen: seen.add(x); w.append(x); x=sigma(d,x)
    if len(w)>len(best): best=w
print("longest stretch:",len(best))
# extend the display by 2 colourings on each side
x=best[0]; pre=[]
for _ in range(3): x=sigma_inv(d,x); pre.append(x)
post=[]; x=best[-1]
for _ in range(3): x=sigma(d,x); post.append(x)
for c in pre[::-1]+best+post:
    kind,j,sing,xv=d.info(c)
    if kind!='B': print("   %s"%typ[c]); continue
    s,t,u,w=c[j],c[(j+1)%5],c[(j+2)%5],c[(j+3)%5]
    P=comps(c,(s,t)); Pp=comps(c,(u,w))
    R=[K for K in P if j in K][0]; Rp=[K for K in Pp if (j+2)%5 in K][0]
    iP=sorted(len(K) for K in P if K is not R); iPp=sorted(len(K) for K in Pp if K is not Rp)
    A=arcs(d,c); S=side(d,A['aP'],(A['P']+1)%5); pk=min(len(S),m-len(S))
    o=omega(d,c)
    print("   %s j=%d |R|=%2d |R'|=%2d interior st-chains %s uw-chains %s  pocket %2d  omega->%s  escape depth %d%s"%(typ[c],j,len(R),len(Rp),iP,iPp,pk,typ[o],depth(c) if typ[c]=='C' else 0,'   <-- in the stretch' if c in best else ''))
