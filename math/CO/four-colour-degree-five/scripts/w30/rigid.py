# Lemma R test.  Bad colouring c at j, ring (s,t,u,w,t).  Z-family = all colourings obtained by swapping interior chains of the pairs {s,w} and {t,u}
# (the Z-lock n_j ~ n_{j+3} is the same for all of them).  If ALL of them are Y-locked (n_j ~ n_{j+2} by an s-u chain), is the Y-lock "rigid":
# n_j ~ n_{j+2} using only s-vertices of the s-w chain of n_j and u-vertices of the t-u chains that meet the ring?
# usage: plantri -m5 -a N | python3 rigid.py
import sys
sys.path.insert(0,'/home/claude/w25')
from arcs import D5
from lib import canon
from collections import Counter
def comps(d,c,cols):
    seen=set(); out=[]
    for v in range(d.m):
        if v in seen or c[v] not in cols: continue
        K={v}; st=[v]
        while st:
            x=st.pop()
            for y in d.N[x]:
                if y not in K and c[y] in cols: K.add(y); st.append(y)
        seen|=K; out.append(K)
    return out
def linked(d,c,a,b,allowed):
    if a not in allowed or b not in allowed: return False
    K={a}; st=[a]
    while st:
        x=st.pop()
        for y in d.N[x]:
            if y not in K and y in allowed: K.add(y); st.append(y)
    return b in K
tot=Counter(); ex=[]
for line in sys.stdin:
    parts=line.split(); n=int(parts[0]); rots=parts[1].split(',')
    for v in range(n):
        if len(rots[v])!=5: continue
        d=D5(line,v)
        for c in d.cols:
            kind,j,sing,x=d.info(c)
            if kind!='B': continue
            s,t,u,w=c[j],c[(j+1)%5],c[(j+2)%5],c[(j+3)%5]
            for (U,W,far,tag) in ((u,w,(j+2)%5,'Y'),(w,u,(j+3)%5,'Z')):
                # lock tested: n_j ~ far in colours {s,U}; the family that keeps the OTHER lock: pairs {s,W} and {t,U}
                su={y for y in range(d.m) if c[y] in (s,U)}
                if not linked(d,c,j,far,su): continue                      # this lock is open
                tot[tag+' locks']+=1
                A=comps(d,c,(s,W)); B=comps(d,c,(t,U))
                ringA=[K for K in A if any(r in K for r in range(5))]; ringB=[K for K in B if any(r in K for r in range(5))]
                inter=[K for K in A+B if not any(r in K for r in range(5))]
                rigid=set()
                for K in ringA: rigid|={y for y in K if c[y]==s}
                for K in ringB: rigid|={y for y in K if c[y]==U}
                R=linked(d,c,j,far,rigid)
                k=len(inter)
                if k>12: tot['skipped (too many chains)']+=1; continue
                allL=True
                val=s^W   # value of the pair {s,W} = {t,U}
                for mask in range(1,1<<k):
                    l=list(c)
                    for i in range(k):
                        if mask>>i&1:
                            for y in inter[i]: l[y]^=val
                    su2={y for y in range(d.m) if l[y] in (s,U)}
                    if not linked(d,l,j,far,su2): allL=False; break
                tot[tag+(' family all locked' if allL else ' family not all locked')+(' / rigid' if R else ' / not rigid')]+=1
                if allL and not R and len(ex)<3: ex.append((n,v,c,tag,k))
for k in sorted(tot): print("%8d  %s"%(tot[k],k))
print("examples (family all locked but lock not rigid):",ex)
