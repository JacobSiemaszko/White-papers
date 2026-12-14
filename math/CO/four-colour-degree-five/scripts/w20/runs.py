# Locked runs in particle orbits: for every maximal run of locked colourings (or pure rotation cycle) print the sequence of
# iota (number of interior chains, all pairs), I_s (special colour), and u = number of interior chains whose single swap unlocks.
# usage: python3 runs.py "-m5 -a 17" [minlen]
import sys, subprocess, itertools
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4')
from orbits import D5
from lib import canon
from collections import Counter
def chains(d,c):
    out=[]
    for k,l in itertools.combinations(range(4),2):
        seen=set()
        for s0 in range(d.m):
            if s0 in seen or c[s0] not in (k,l): continue
            K={s0}; st=[s0]
            while st:
                x=st.pop()
                for y in d.N[x]:
                    if y not in K and c[y] in (k,l): K.add(y); st.append(y)
            seen|=K
            if all(x>=5 for x in K): out.append(((k,l),frozenset(K)))
    return out
def stats(d,c,typ):
    ch=chains(d,c); j=d.info(c)[1]; a=c[j]
    Is=sum(1 if a in p else -1 for p,K in ch); un=0
    for (k,l),K in ch:
        l2=list(c)
        for x in K: l2[x]=k+l-l2[x]
        if typ[canon(tuple(l2))]!='C': un+=1
    return len(ch),Is,un
if __name__=="__main__":
    args=sys.argv[1].split(); minlen=int(sys.argv[2]) if len(sys.argv)>2 else 2
    out=subprocess.run(['/home/claude/bin_plantri']+args,capture_output=True,text=True).stdout
    hist=Counter(); shown=0; zero_unlock=Counter()
    for line in out.splitlines():
        parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
        for v in range(n):
            if len(rot[v])!=5: continue
            d=D5(line,v); typ={c:d.typ(c) for c in d.cols}
            for orb in d.orbits():
                s=[typ[c] for c in orb]; L=len(orb)
                if 'C' not in s: continue
                if all(t=='C' for t in s): runs=[list(range(L))]; cyc=True
                else:
                    cyc=False; runs=[]; i0=next(i for i in range(L) if s[i]!='C'); cur=[]
                    for k in range(1,L+1):
                        i=(i0+k)%L
                        if s[i]=='C': cur.append(i)
                        else:
                            if cur: runs.append(cur); cur=[]
                for r in runs:
                    hist[(len(r),cyc)]+=1
                    if len(r)>=minlen:
                        st=[stats(d,orb[i],typ) for i in r]
                        zero_unlock[(len(r), sum(1 for x in st if x[2]==0))]+=1
                        if shown<12:
                            shown+=1; print('n=%d v=%d %s len=%d  iota:%s  I_s:%s  unlocking:%s'%(n,v,'CYCLE' if cyc else 'run',len(r),[x[0] for x in st],[x[1] for x in st],[x[2] for x in st]))
    print('run lengths (len, cyclic): count', sorted(hist.items()))
    print('(len, number of members without an unlocking interior swap): count', sorted(zero_unlock.items()))
