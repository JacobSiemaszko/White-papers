# Pure rotation cycles: step identity  xi_i + xi_{i+1} + zeta_i + eta_{i+1} = 1 + delta(S_i),  zeta_{i+1} = eta_i,  and the summed form
#   sum_i (xi_i + eta_i) = P/2 + (1/2) sum_i delta(S_i),   delta(S) = nu(S_s) - nu(S_u), nu = 2 - deg_D  (zero when the pocket is one chain without holes).
# xi = int (s,t) - int (u,w) chains; eta = int (s,u) - int (t,w); zeta = int (s,w) - int (t,u)   (roles of the colouring).
import sys
sys.path.insert(0,'/home/claude/w25'); sys.path.insert(0,'/home/claude/w33')
from arcs import D5, sigma, side
from windall import lmove, comps
from collections import Counter
def imb(d,c,p,q):
    a=sum(1 for K in comps(d,c,p) if not any(r in K for r in range(5)))
    b=sum(1 for K in comps(d,c,q) if not any(r in K for r in range(5)))
    return a-b
tot=0; holes=Counter(); sums=Counter(); xe=Counter()
for fn in sys.argv[1:]:
    lines=[l.strip() for l in open(fn)]
    for k in range(0,len(lines),2):
        line=lines[k]; v=int(lines[k+1].split()[1].split('=')[1])
        d=D5(line,v); m=d.m; typ={c:d.typ(c) for c in d.cols}; seen=set()
        for c0 in d.cols:
            if c0 in seen or typ[c0]!='C': continue
            o=[c0]; x=sigma(d,c0)
            while x!=c0: o.append(x); x=sigma(d,x)
            seen|=set(o)
            if any(typ[y]!='C' for y in o): continue
            c=c0; rec=[]
            while True:
                kind,j,sing,xx=d.info(c); s,t,u,w=c[j],c[(j+1)%5],c[(j+2)%5],c[(j+3)%5]
                c2,S=lmove(d,c,(j+1)%5)
                dl=sum(2-len(d.N[y]) for y in S if c[y]==s)-sum(2-len(d.N[y]) for y in S if c[y]==u)
                rec.append((imb(d,c,(s,t),(u,w)),imb(d,c,(s,u),(t,w)),imb(d,c,(s,w),(t,u)),dl,any(c[y] in (s,u) for y in S)))
                c=c2
                if c==c0: break
            P=len(rec)
            for i in range(P):
                xi,eta,zeta,dl,hole=rec[i]; xi2,eta2,zeta2,_,_=rec[(i+1)%P]
                assert xi+xi2+zeta+eta2==1+dl, "step identity"
                assert zeta2==eta, "zeta' = eta"
                assert hole or dl==0
            sx=sum(r[0] for r in rec); se=sum(r[1] for r in rec); sd=sum(r[3] for r in rec)
            assert 2*(sx+se)==P+sd
            tot+=1; holes[sum(1 for r in rec if r[4])]+=1; sums[(P,sx+se)]+=1; xe[(P,sx,se)]+=1
print("pure cycles:",tot,"; step identity, zeta'=eta and summed identity hold in all")
print("number of steps (per cycle) whose pocket has holes:",sorted(holes.items()))
print("(P, sum(xi+eta)) :",sorted(sums.items()))
print("smallest sum xi:",min(k[1] for k in xe),"; smallest sum eta:",min(k[2] for k in xe))
