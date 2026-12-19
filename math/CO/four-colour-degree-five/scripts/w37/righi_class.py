# Tests the statements of our note about a completely locked Kempe class
# on the examples of M. A. Righi (witnessNN.txt, read as data).
import sys, itertools
from collections import deque
def load(fn):
    E=[];C=[];n=None
    for ln in open(fn):
        p=ln.split()
        if not p or p[0]=='#': continue
        if p[0]=='V': n=int(p[1])
        elif p[0]=='E': E.append((int(p[1]),int(p[2])))
        elif p[0]=='C': C.append(p[3])
    return n,E,C
n,E,C=load(sys.argv[1])
adjT=[set() for _ in range(n)]
for x,y in E: adjT[x].add(y); adjT[y].add(x)
degT=[len(a) for a in adjT]
V=list(range(1,n)); m=n-1
adj={x:[y for y in adjT[x] if y!=0] for x in V}
degD={x:len(adj[x]) for x in V}
ring=[1,2,3,4,5]
for i in range(5): assert ring[(i+1)%5] in adjT[ring[i]]
def canon(col):
    mp={};out=[]
    for x in V:
        c=col[x]
        if c not in mp: mp[c]=len(mp)
        out.append(mp[c])
    return tuple(out)
def tocol(s): return {x:'abcd'.index(s[x-1]) for x in V}
def chain(col,x,pair):
    seen={x};dq=deque([x])
    while dq:
        u=dq.popleft()
        for w in adj[u]:
            if w not in seen and col[w] in pair: seen.add(w);dq.append(w)
    return seen
def chains(col,pair):
    out=[];seen=set()
    for x in V:
        if col[x] in pair and x not in seen:
            ch=chain(col,x,pair);seen|=ch;out.append(ch)
    return out
def swap(col,ch,pair):
    p,q=pair;c=dict(col)
    for x in ch: c[x]=q if col[x]==p else p
    return c
pairs=list(itertools.combinations(range(4),2))
# Kempe class up to colour names
start=tocol(C[0]); cls={canon(start):start}; dq=deque([start])
while dq:
    col=dq.popleft()
    for pr in pairs:
        for ch in chains(col,pr):
            c2=swap(col,ch,pr);k=canon(c2)
            if k not in cls: cls[k]=c2;dq.append(c2)
    assert len(cls)<5000
print("class size",len(cls),"| listed colourings inside:",all(canon(tocol(s)) in cls for s in C))
def special(col):
    rc=[col[r] for r in ring]
    if len(set(rc))!=4: return None
    for j in range(5):
        if rc[(j+1)%5]==rc[(j+4)%5]: return j
ringset=set(ring)
def info(col):
    j=special(col); assert j is not None
    nj=ring[j]; n1=ring[(j+1)%5]; n2=ring[(j+2)%5]; n3=ring[(j+3)%5]; n4=ring[(j+4)%5]
    a,b,c,d=col[nj],col[n1],col[n2],col[n3]
    return j,(nj,n1,n2,n3,n4),(a,b,c,d)
def rot(col):               # chain rotation: swap K_1 = b-d chain of n_{j+1}
    j,(nj,n1,n2,n3,n4),(a,b,c,d)=info(col)
    return swap(col,chain(col,n1,(b,d)),(b,d))
def oddcount(S): return sum(degT[x]%2 for x in S)
ok=dict(bad=True,locked=True,rot_in_class=True,rot_special=True,type_rel=True,type_flip=True,
        inner_even=True,K_odd=True,join_odd=True,ident=True,free0=True,Istep=True,pair_has_inner=True)
bal=0; Bj={}; inner_counts=[]
members=list(cls.values())
for col in members:
    j,(nj,n1,n2,n3,n4),(a,b,c,d)=info(col)
    ac=chain(col,nj,(a,c)); ad=chain(col,nj,(a,d))
    if not (n2 in ac and n3 in ad): ok['locked']=False
    K1=chain(col,n1,(b,d)); K4=chain(col,n4,(b,c))
    if oddcount(K1)%2!=1 or oddcount(K4)%2!=1: ok['K_odd']=False
    if oddcount(ac)%2!=1 or oddcount(ad)%2!=1: ok['join_odd']=False
    o=[sum(degT[x]%2 for x in V if col[x]==k)%2 for k in range(4)]
    if not (o[b]==o[c]==o[d]==(o[a]+1)%2): ok['type_rel']=False
    typ=o[a]; Bj.setdefault(j,[0,0])[typ]+=1
    # chains inside D per pair
    inn={}
    for pr in pairs:
        chs=chains(col,pr); ins=[ch for ch in chs if not (ch&ringset)]
        inn[pr]=len(ins)
        for ch in ins:
            if oddcount(ch)%2!=0: ok['inner_even']=False
    def I(k): return sum(v for pr,v in inn.items() if k in pr)-sum(v for pr,v in inn.items() if k not in pr)
    # counting identity p(k)-q(k) = 2|V_k| + m - sum deg_D
    for k in range(4):
        p=sum(len(chains(col,pr)) for pr in pairs if k in pr)
        q=sum(inn[pr] for pr in pairs if k not in pr)
        Vk=[x for x in V if col[x]==k]
        if p-q!=2*len(Vk)+m-sum(degD[x] for x in Vk): ok['ident']=False
    Va=[x for x in V if col[x]==a]
    if 2*len(Va)+m-3-sum(degD[x] for x in Va)-I(a)!=0: ok['free0']=False
    def key(p,q): return tuple(sorted((p,q)))
    bal+=(inn[key(a,b)]-inn[key(c,d)])+(inn[key(a,c)]-inn[key(b,d)])
    tot=sum(inn.values()); inner_counts.append(tot)
    c2=rot(col)
    if canon(c2) not in cls: ok['rot_in_class']=False
    j2,_,(a2,b2,c2c,d2)=info(c2)
    if j2!=(j+2)%5: ok['rot_special']=False
    o2=[sum(degT[x]%2 for x in V if c2[x]==k)%2 for k in range(4)]
    if o2[a2]==typ: ok['type_flip']=False
    inn2={pr:len([ch for ch in chains(c2,pr) if not (ch&ringset)]) for pr in pairs}
    def I2(k): return sum(v for pr,v in inn2.items() if k in pr)-sum(v for pr,v in inn2.items() if k not in pr)
    if not (I2(c)==I(c)+1 and I2(a)==I(a)-1): ok['Istep']=False
    if tot==0 and sum(inn2.values())==0: ok['pair_has_inner']=False
# cycles of the chain rotation
seen=set();cyc=[]
for col in members:
    k=canon(col)
    if k in seen: continue
    L=0;c=col
    while canon(c) not in seen:
        seen.add(canon(c));c=rot(c);L+=1
    cyc.append(L)
print("rotation cycles:",cyc)
print("B_j [even,odd]:",dict(sorted(Bj.items())))
print("sum over class of (ab-cd)+(ac-bd) inner chains:",bal," = half per colouring:",2*bal==len(members))
print("chains inside D per colouring (sorted):",sorted(inner_counts))
for k,v in ok.items(): print(f"{k:16s}",v)
