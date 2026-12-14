# Check the free-move formula: for a bad colouring of D with ring (a,b,c,d,b) read from the special vertex n_j,
#   (number of open free moves) = 2|V_a| + m - 3 - (sum of deg_D over V_a) - I(a),
# where I(a) = (#interior chains of the pairs containing a) - (#interior chains of the other pairs).
# A free move is open when n_j is not joined to n_{j+2} by an a-c chain (resp. to n_{j+3} by an a-d chain).
# usage: python3 freemove.py "-m5 -a 17" "-a 10"
import sys, subprocess, itertools
from orbits import D5
from collections import Counter
tab=Counter()
def comp(d,c,s,pair):
    K={s}; st=[s]
    while st:
        u=st.pop()
        for w in d.N[u]:
            if w not in K and c[w] in pair: K.add(w); st.append(w)
    return K
def interior(d,c):
    res={}
    for k,l in itertools.combinations(range(4),2):
        seen=set(); inte=0
        for s in range(d.m):
            if s in seen or c[s] not in (k,l): continue
            K=comp(d,c,s,(k,l)); seen|=K; inte+=all(u>=5 for u in K)
        res[(k,l)]=inte
    return res
for args in sys.argv[1:]:
    out=subprocess.run(['/home/claude/bin_plantri']+args.split(),capture_output=True,text=True).stdout
    for line in out.splitlines():
        parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
        for v in range(n):
            if len(rot[v])!=5: continue
            d=D5(line,v); deg=[len(x) for x in d.N]
            for c in d.cols:
                if d.info(c)[0]!='B': continue
                j=d.info(c)[1]; n0,n2,n3=j,(j+2)%5,(j+3)%5; a=c[n0]
                f=(n2 not in comp(d,c,n0,(a,c[n2])))+(n3 not in comp(d,c,n0,(a,c[n3])))
                it=interior(d,c); Ia=sum(x for p,x in it.items() if a in p)-sum(x for p,x in it.items() if a not in p)
                Va=[u for u in range(d.m) if c[u]==a]
                tab[(args, f==2*len(Va)+d.m-3-sum(deg[u] for u in Va)-Ia)]+=1
for k,v in sorted(tab.items(),key=str): print(k,v)
