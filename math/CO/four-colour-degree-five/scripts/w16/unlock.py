# For every locked colouring: which interior chain swaps (by pair type relative to the roles s=special, t=doubled, u=colour of n_{j+2}, w=colour of n_{j+3}) unlock it?
import sys, subprocess, itertools
sys.path.insert(0,'/home/claude/w4')
from orbits import D5
from lib import canon
from collections import Counter
tab=Counter(); tot=0; none=0
for args in sys.argv[1:]:
    out=subprocess.run(['/home/claude/bin_plantri']+args.split(),capture_output=True,text=True).stdout
    for line in out.splitlines():
        parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
        for v in range(n):
            if len(rot[v])!=5: continue
            d=D5(line,v)
            tcache={}
            def typ(c):
                if c not in tcache: tcache[c]=d.typ(c)
                return tcache[c]
            for c in d.cols:
                if d.info(c)[0]!='B' or typ(c)!='C': continue
                tot+=1; j=d.info(c)[1]; role={c[j]:'s',c[(j+1)%5]:'t',c[(j+2)%5]:'u',c[(j+3)%5]:'w'}
                any_un=False
                for k,l in itertools.combinations(range(4),2):
                    name=''.join(sorted(role[k]+role[l])); seen=set()
                    for s0 in range(5,d.m):
                        if s0 in seen or c[s0] not in (k,l): continue
                        K={s0}; st=[s0]
                        while st:
                            x=st.pop()
                            for y in d.N[x]:
                                if y not in K and c[y] in (k,l): K.add(y); st.append(y)
                        seen|=K
                        if any(x<5 for x in K): continue
                        l2=list(c)
                        for x in K: l2[x]=k+l-l2[x]
                        t2=typ(canon(tuple(l2)))
                        tab[(name,'exists')]+=1
                        if t2!='C': tab[(name,'unlocks')]+=1; any_un=True
                        tab[(name,'size1' if len(K)==1 else 'size>1', t2!='C')]+=1
                if not any_un: none+=1
print("locked colourings",tot,"with no unlocking interior swap",none)
for k,v in sorted(tab.items(),key=str): print(" ",k,v)
