# Check (1) the chain identity: for every colour k of a colouring of D,
#   (#Kempe chains of the three pairs containing k) - (#interior chains of the three pairs avoiding k) = 2|V_k| + m - sum of deg_D over V_k
# and (2) for locked c with T_1(c) locked: I_s(T_1 c) = I_u(c) + 1, I_w(T_1 c) = I_s(c) - 1, where I(k) = (#interior chains through k) - (#interior chains avoiding k).
import sys, subprocess, itertools
from orbits import D5
from collections import Counter
out=subprocess.run(['/home/claude/bin_plantri']+sys.argv[1:],capture_output=True,text=True).stdout; tab=Counter()
def chains(d,c):
    res={}
    for k,l in itertools.combinations(range(4),2):
        seen=set(); tot=0; inte=0
        for s in range(d.m):
            if s in seen or c[s] not in (k,l): continue
            K={s}; st=[s]
            while st:
                u=st.pop()
                for w in d.N[u]:
                    if w not in K and c[w] in (k,l): K.add(w); st.append(w)
            seen|=K; tot+=1; inte+=all(u>=5 for u in K)
        res[(k,l)]=(tot,inte)
    return res
def I(ch,k): return sum(v[1] for p,v in ch.items() if k in p)-sum(v[1] for p,v in ch.items() if k not in p)
for line in out.splitlines():
    parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
    for v in range(n):
        if len(rot[v])!=5: continue
        d=D5(line,v); deg=[len(x) for x in d.N]
        for c in d.cols:
            ch=chains(d,c)
            for k in set(c):
                lhs=sum(vv[0] for p,vv in ch.items() if k in p)-sum(vv[1] for p,vv in ch.items() if k not in p)
                Vk=[u for u in range(d.m) if c[u]==k]; rhs=2*len(Vk)+d.m-sum(deg[u] for u in Vk)
                tab[("identity",lhs==rhs)]+=1
            if d.info(c)[0]=='B' and d.typ(c)=='C':
                j=d.info(c)[1]; n0,n1,n2,n3=[(j+i)%5 for i in range(4)]
                # T_1: swap chain of n1 in pair {c[n1], c[n3]}
                K={n1}; st=[n1]; pair=(c[n1],c[n3])
                while st:
                    u=st.pop()
                    for w in d.N[u]:
                        if w not in K and c[w] in pair: K.add(w); st.append(w)
                l=list(c)
                for u in K: l[u]=pair[0]+pair[1]-l[u]
                c2=tuple(l)
                from lib import canon
                cc=canon(c2)
                if cc in d.index and d.info(cc)[0]=='B' and d.typ(cc)=='C':
                    ch2=chains(d,c2)
                    s,t,u_,w_=c[n0],c[n1],c[n2],c[n3]
                    tab[("I_s' = I_u + 1", I(ch2,u_)==I(ch,u_)+1)]+=1   # new special colour is the old colour u (class unchanged)
                    tab[("I_w' = I_s - 1", I(ch2,s)==I(ch,s)-1)]+=1
                    tab[("both triply rigid", all(vv[1]==0 for vv in ch.values()) and all(vv[1]==0 for vv in ch2.values()))]+=1
print(sys.argv[1:],dict(sorted(tab.items(),key=str)))
