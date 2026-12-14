# Check of the counting identity for a partition:  2|A| - deg(A) + 2m - 8 = kappa(A) - kappa(B)
# for the three partitions of every colouring, and of the lock formulas for bad colourings.
import sys, itertools
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4')
from orbits import D5
from collections import Counter
def comps(d,c,cols):
    seen=set(); ring=inner=0
    for s0 in range(d.m):
        if s0 in seen or c[s0] not in cols: continue
        K={s0}; st=[s0]
        while st:
            x=st.pop()
            for y in d.N[x]:
                if y not in K and c[y] in cols: K.add(y); st.append(y)
        seen|=K
        if min(K)<5: ring+=1
        else: inner+=1
    return ring,inner
tot=Counter()
for ln in sys.stdin:
    ln=ln.strip()
    if not ln: continue
    rot=ln.split()[1].split(',')
    for v in range(len(rot)):
        if len(rot[v])!=5: continue
        d=D5(ln,v); deg=[len(d.N[u]) for u in range(d.m)]; m=d.m
        for c in d.cols:
            for p,q in ((0,1),(0,2),(0,3)):
                A={p,q}; B={0,1,2,3}-A
                VA=[u for u in range(m) if c[u] in A]
                lhs=2*len(VA)-sum(deg[u] for u in VA)+2*m-8
                ra,ia=comps(d,c,A); rb,ib=comps(d,c,B)
                tot['identity checked']+=1
                if lhs!=(ra+2*ia)-(rb+2*ib): tot['IDENTITY FAILS']+=1
            kind,j,sing,x=d.info(c)
            if kind=='B':
                s,t,u,w=c[j],c[(j+1)%5],c[(j+2)%5],c[(j+3)%5]
                def Phi(cols):
                    VA=[v2 for v2 in range(m) if c[v2] in cols]; return 2*len(VA)-sum(deg[v2] for v2 in VA)+2*m
                def joined(a,b,cols):
                    K={a}; st=[a]
                    while st:
                        x0=st.pop()
                        for y0 in d.N[x0]:
                            if y0 not in K and c[y0] in cols: K.add(y0); st.append(y0)
                    return int(b in K)
                N=lambda cols: comps(d,c,cols)[1]
                xi=N({s,t})-N({u,w}); eta=N({s,w})-N({t,u}); zeta=N({s,u})-N({t,w})
                x1=joined(j,(j+2)%5,{s,u}); x2=joined(j,(j+3)%5,{s,w})
                tot['bad checked']+=1
                if Phi({s,t})!=8+2*xi or Phi({s,w})!=9-2*x2+2*eta or Phi({s,u})!=9-2*x1+2*zeta: tot['LOCK FORMULA FAILS']+=1
print(dict(tot))
