# For cases (graph line + vertex) with several Kempe classes: Kempe classes, particle orbits inside each class, cyclic type patterns, longest run of locked colourings.
# input lines: "CASE <v> <plantri line>"   usage: python3 classorb.py multi_cases.txt [maxcases]
import sys, itertools
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4')
from orbits import D5
from lib import canon
from collections import Counter, defaultdict
def kempe_classes(d):
    idx=d.index; par=list(range(len(d.cols)))
    def find(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for ci,c in enumerate(d.cols):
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
                l2=list(c)
                for x in K: l2[x]=k+l-l2[x]
                j=idx[canon(tuple(l2))]; a,b=find(ci),find(j)
                if a!=b: par[a]=b
    cls=defaultdict(list)
    for ci,c in enumerate(d.cols): cls[find(ci)].append(c)
    return list(cls.values())
def orbits_of(d,members,nb):
    seen=set(); out=[]
    for c in members:
        if c in seen: continue
        cyc=[c]; seen.add(c); prev=None; cur=c
        while True:
            a,b=nb[cur]
            nx=a if (prev is None or b==prev) and not (prev is not None and a==prev and b!=prev) else b
            if prev is not None:
                nx=b if a==prev else a
                if a==b: nx=a
            prev,cur=cur,nx
            if cur==c: break
            seen.add(cur); cyc.append(cur)
        out.append(cyc)
    return out
def pattern(d,cyc,typ):
    code={'A':'a','B':'b','C':'c','G0':'0','G1':'1','G2':'2'}
    s=''.join(code[typ[c]] for c in cyc)
    return min(min(s[i:]+s[:i] for i in range(len(s))),min(s[::-1][i:]+s[::-1][:i] for i in range(len(s))))
def maxlocked(s):
    if set(s)=={'c'}: return len(s)
    t=s+s; best=0; cur=0
    for ch in t:
        cur=cur+1 if ch=='c' else 0; best=max(best,cur)
    return best
if __name__=="__main__":
    lines=[l for l in open(sys.argv[1]) if l.startswith('CASE')]
    if len(sys.argv)>2: lines=lines[:int(sys.argv[2])]
    tot=Counter(); pats=Counter(); examples={}
    for ln in lines:
        _,v,rest=ln.split(' ',2); v=int(v); line=rest.strip()
        d=D5(line,v); typ={c:d.typ(c) for c in d.cols}
        nb={c:[d.move(c,i)[0] for i in d.info(c)[2]] for c in d.cols}
        cls=kempe_classes(d); cls.sort(key=len,reverse=True)
        for rank,members in enumerate(cls):
            orbs=orbits_of(d,members,nb); ps=sorted(pattern(d,o,typ) for o in orbs)
            good=sum(typ[c][0]=='G' for c in members); bad=len(members)-good
            ml=max(maxlocked(p) for p in ps)
            kind='main' if rank==0 else 'other'
            tot[(kind,'maxrun',min(ml,3))]+=1
            if rank>0:
                key=(len(members),good,bad,tuple(ps)); pats[key]+=1; examples.setdefault(key,(line,v))
    for k,v in sorted(tot.items(),key=str): print(k,v)
    print('non-main classes: (size, good, bad, orbit patterns) x count')
    for k,v in sorted(pats.items()): print(' ',k[0],k[1],k[2],' '.join(k[3]),' x',v)
