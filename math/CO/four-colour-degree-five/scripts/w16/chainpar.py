import sys, subprocess
from orbits import D5
from collections import Counter
out=subprocess.run(['/home/claude/bin_plantri']+sys.argv[1:],capture_output=True,text=True).stdout; tab=Counter()
for line in out.splitlines():
    parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
    for v in range(n):
        if len(rot[v])!=5: continue
        d=D5(line,v); degT=[len(d.N[u])+(1 if u<5 else 0) for u in range(d.m)]
        def chain(c,s,t):
            K={s}; st=[s]
            while st:
                u=st.pop()
                for w in d.N[u]:
                    if w not in K and (c[w]==c[s] or c[w]==c[s]^t): K.add(w); st.append(w)
            return K
        for c in d.cols:
            if d.info(c)[0]!='B' or d.typ(c)!='C': continue
            j=d.info(c)[1]; n0,n1,n2,n3,n4=[(j+i)%5 for i in range(5)]
            K1=chain(c,n1,c[n1]^c[n3]); K4=chain(c,n4,c[n4]^c[n2]); L2=chain(c,n0,c[n0]^c[n2]); L3=chain(c,n0,c[n0]^c[n3])
            for name,K in (("K1",K1),("K4",K4),("L02",L2),("L03",L3)): tab[(name,sum(degT[u]%2 for u in K)%2)]+=1
            # interior chains
            for t in (1,2,3):
                seen=set()
                for s in range(5,d.m):
                    if s in seen: continue
                    K=chain(c,s,t); seen|=K
                    if all(u>=5 for u in K): tab[("interior",sum(degT[u]%2 for u in K)%2)]+=1
print(sys.argv[1:],dict(sorted(tab.items())))
