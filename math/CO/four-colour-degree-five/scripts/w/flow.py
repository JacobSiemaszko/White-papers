# For discs with a 5-ring: can every bad colouring ship one unit to good colourings within r Kempe swaps,
# each good receiving at most 3?  (max-flow test for r = 1, 2, 3)
import sys, random, itertools, numpy as np
from collections import defaultdict
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow
random.seed(2)
def discs_from(fn,nmax,k):
    seen=set(); out=[]
    for l in open(fn):
        a=l.split('|'); n=int(a[0])
        if n>nmax or a[2] in seen: continue
        seen.add(a[2]); out.append((n,list(map(int,a[1].split())),[tuple(map(int,f.split(','))) for f in a[3].split()]))
    random.shuffle(out); return out[:k]
deep="0,1,2 9,4,10 0,2,3 1,5,8 0,3,4 7,9,11 0,4,5 10,5,8 0,5,1 10,6,9 3,11,2 4,9,11 2,7,11 3,4,11 1,7,2 10,6,8 5,4,10 6,7,8 9,6,7 1,7,8"
D=[(12,[1,2,3,4,5],[tuple(map(int,f.split(','))) for f in deep.split()])]+discs_from('r5.txt',int(sys.argv[1]),int(sys.argv[2]))
res=defaultdict(int)
for n,ring,faces in D:
    A=defaultdict(set)
    for f in faces:
        if 0 in f: continue
        for x in f: A[x]|=set(f)-{x}
    order=list(ring); rest=set(A)-set(ring)
    while rest:
        x=max(rest,key=lambda y:len(A[y]&set(order))); order.append(x); rest.remove(x)
    pos={v:i for i,v in enumerate(order)}; N=[[pos[w] for w in A[v]] for v in order]; m=len(order)
    cols=[]; col=[0]*m
    def rec(i,mx):
        if i==m: cols.append(tuple(col)); return
        used={col[y] for y in N[i] if y<i}
        for c in range(min(mx+1,3)+1):
            if c not in used: col[i]=c; rec(i+1,max(mx,c))
    rec(0,-1); idx={c:i for i,c in enumerate(cols)}
    adj=[set() for _ in cols]
    for ci,c in enumerate(cols):
        for a,b in itertools.combinations(range(4),2):
            left={v for v in range(m) if c[v] in (a,b)}
            while left:
                s=left.pop(); comp=[s]; st=[s]
                while st:
                    u=st.pop()
                    for w in N[u]:
                        if w in left: left.remove(w); comp.append(w); st.append(w)
                d=list(c)
                for u in comp: d[u]=a+b-d[u]
                mp={};e=[]
                for x in d:
                    if x not in mp: mp[x]=len(mp)
                    e.append(mp[x])
                j=idx[tuple(e)]
                if j!=ci: adj[ci].add(j)
    good=[len(set(c[:5]))==3 for c in cols]; bads=[i for i in range(len(cols)) if not good[i]]; goods=[i for i in range(len(cols)) if good[i]]
    res['discs']+=1
    if not bads: continue
    gi={g:t for t,g in enumerate(goods)}
    reach=[]
    for b in bads:
        dist={b:0}; fr=[b]; lv=[set(),set(),set()]
        for r in range(1,4):
            nf=[]
            for u in fr:
                for w in adj[u]:
                    if w not in dist: dist[w]=r; nf.append(w)
            fr=nf
        reach.append(dist)
    for r in (1,2,3):
        S=0; T=1; nb=len(bads); ng=len(goods); rows=[];cc=[];vv=[]
        for t,b in enumerate(bads):
            rows.append(S);cc.append(2+t);vv.append(1)
            for w,dw in reach[t].items():
                if good[w] and dw<=r: rows.append(2+t);cc.append(2+nb+gi[w]);vv.append(1)
        for g in range(ng): rows.append(2+nb+g);cc.append(T);vv.append(3)
        M=csr_matrix((vv,(rows,cc)),shape=(2+nb+ng,2+nb+ng),dtype=np.int32)
        fl=maximum_flow(M,S,T).flow_value
        if fl==nb: res['feasible r=%d'%r]+=1
        else: res['INFEASIBLE r=%d'%r]+=1
print(dict(res))
