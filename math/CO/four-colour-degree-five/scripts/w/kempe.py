# For discs with a 5-ring: split 4-colourings into Kempe classes; compare good (ring 3 colours) vs bad (ring 4) per class.
import sys, random, itertools
from collections import defaultdict
from fractions import Fraction
random.seed(1)
def canon(col,order):
    mp={};out=[]
    for v in order:
        c=col[v]
        if c not in mp: mp[c]=len(mp)
        out.append(mp[c])
    return tuple(out)
seen=set(); discs=[]
for l in open('r5.txt'):
    a=l.split('|'); n=int(a[0])
    if n>int(sys.argv[1]) or n<int(sys.argv[3]): continue
    key=a[2].strip()
    if key in seen: continue
    seen.add(key); discs.append((n,list(map(int,a[1].split())),[tuple(map(int,f.split(','))) for f in a[3].split()]))
random.shuffle(discs); discs=sorted(discs[:int(sys.argv[2])],key=lambda t:t[0])
worst=None; stats=defaultdict(int)
for n,ring,faces in discs:
    A=defaultdict(set)
    for f in faces:
        if 0 in f: continue
        for x in f: A[x]|=set(f)-{x}
    V=ring+[x for x in sorted(A) if x not in ring]
    # order so each next vertex has many coloured neighbours
    order=list(ring); rest=set(V)-set(ring)
    while rest:
        x=max(rest,key=lambda y:len(A[y]&set(order))); order.append(x); rest.remove(x)
    cols=[]
    col={}
    def rec(i,mx):
        if i==len(order): cols.append(tuple(col[v] for v in order)); return
        x=order[i]; used={col[y] for y in A[x] if y in col}
        for c in range(min(mx+1,3)+1):
            if c not in used:
                col[x]=c; rec(i+1,max(mx,c)); del col[x]
    rec(0,-1)
    idx={c:i for i,c in enumerate(cols)}; par=list(range(len(cols)))
    def find(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    pos={v:i for i,v in enumerate(order)}
    for ci,c in enumerate(cols):
        for a,b in itertools.combinations(range(4),2):
            vs=[v for v in order if c[pos[v]] in (a,b)]; left=set(vs)
            while left:
                s=left.pop(); comp={s}; st=[s]
                while st:
                    u=st.pop()
                    for w in A[u]:
                        if w in left: left.remove(w); comp.add(w); st.append(w)
                d=list(c)
                for u in comp: d[pos[u]]=a+b-d[pos[u]]
                mp={};e=[]
                for x in d:
                    if x not in mp: mp[x]=len(mp)
                    e.append(mp[x])
                j=idx[tuple(e)]; ra,rb=find(ci),find(j)
                if ra!=rb: par[ra]=rb
    cls=defaultdict(lambda:[0,0])
    for ci,c in enumerate(cols):
        good=len(set(c[:5]))==3; cls[find(ci)][0 if good else 1]+=1
    stats['discs']+=1; stats['classes']+=len(cls)
    g=sum(x[0] for x in cls.values()); b=sum(x[1] for x in cls.values())
    assert 3*g>=b
    for k,(gg,bb) in cls.items():
        if gg==0: stats['classes with no good colouring']+=1
        if 3*gg<bb:
            stats['classes violating 3*good>=bad']+=1
            fr=Fraction(gg,gg+bb)
            if worst is None or fr<worst[0]: worst=(fr,n,gg,bb,len(cls),g,b)
    if len(cls)>1: stats['discs with >1 Kempe class']+=1
print(dict(stats)); print("worst class (fraction good, n, good, bad, #classes in disc, disc good, disc bad):",worst)
