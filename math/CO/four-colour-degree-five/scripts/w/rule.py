# Step 2: search by LP for ONE uniform charging rule on Kempe moves for discs with a 5-ring.
# Flow leaves a bad colouring along ring-touching Kempe swaps; amount depends only on the local ring signature
# (ring colour pattern + how ring vertices are grouped into two-colour components, for all three colour splits).
# Need: every bad colouring ends with net outflow >= 1, every good colouring receives <= 3.
import sys, random, itertools, numpy as np, pickle
from collections import defaultdict
from scipy.optimize import linprog
import scipy.sparse as sp
random.seed(3)
R=5
DIH=[[(r+(-i if f else i))%R for i in range(R)] for r in range(R) for f in (0,1)]
SPL=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
def first_occ(seq):
    mp={};out=[]
    for x in seq:
        if x not in mp: mp[x]=len(mp)
        out.append(mp[x])
    return tuple(out),mp
def canon_sig(ring,L,move=None):
    best=None;bestmoves=[]
    for g in DIH:
        rg=[ring[i] for i in g]; rr,pi=first_occ(rg)
        full=dict(pi)
        for c in range(4):
            if c not in full: full[c]=len(full)   # unused colours (ring uses 3): arbitrary but handled below
        cands=[full]
        if len(pi)==3:   # one colour absent from ring: unique completion
            pass
        for pm in cands:
            newL=[None]*3; mv=None
            for s,(p,q) in enumerate(SPL):
                a,b=pm[p[0]],pm[p[1]]
                k=(b if a==0 else a if b==0 else None)
                if k is None:
                    c_,d_=pm[q[0]],pm[q[1]]; k=(d_ if c_==0 else c_)
                lab,mp=first_occ([L[s][i] for i in g])
                newL[k-1]=lab
                if move is not None and move[0]==s: mv=(k-1,mp[move[1]])
            sig=(rr,tuple(newL))
            if best is None or sig<best: best=sig;bestmoves=[mv]
            elif sig==best: bestmoves.append(mv)
    return best,(min(bestmoves) if move is not None else None)
def analyse(order,N,c):
    m=len(order); L=[]; comps=[]
    for s,(p,q) in enumerate(SPL):
        lab=[-1]*m; k=0; cl=[]
        for st in range(m):
            if lab[st]<0:
                side=p if c[st] in p else q
                lab[st]=k; stack=[st]; comp=[st]
                while stack:
                    u=stack.pop()
                    for w in N[u]:
                        if lab[w]<0 and c[w] in side: lab[w]=k; stack.append(w); comp.append(w)
                cl.append((side,comp)); k+=1
        L.append(lab); comps.append(cl)
    return L,comps
def load(nmax,k):
    seen=set(); out=[]
    for l in open('r5.txt'):
        a=l.split('|'); n=int(a[0])
        if n>nmax or a[2] in seen: continue
        seen.add(a[2]); out.append((list(map(int,a[1].split())),[tuple(map(int,f.split(','))) for f in a[3].split()]))
    random.shuffle(out); return out[:k]
deep="0,1,2 9,4,10 0,2,3 1,5,8 0,3,4 7,9,11 0,4,5 10,5,8 0,5,1 10,6,9 3,11,2 4,9,11 2,7,11 3,4,11 1,7,2 10,6,8 5,4,10 6,7,8 9,6,7 1,7,8"
D=[([1,2,3,4,5],[tuple(map(int,f.split(','))) for f in deep.split()])]+load(int(sys.argv[1]),int(sys.argv[2]))
var={}; rows_bad=set(); rows_good=set(); nsig=set()
def vid(k):
    if k not in var: var[k]=len(var)
    return var[k]
for ring,faces in D:
    A=defaultdict(set)
    for f in faces:
        if 0 in f: continue
        for x in f: A[x]|=set(f)-{x}
    order=list(ring); rest=set(A)-set(ring)
    while rest:
        x=max(rest,key=lambda y:len(A[y]&set(order))); order.append(x); rest.remove(x)
    pos={v:i for i,v in enumerate(order)}; N=[[pos[w] for w in A[v]] for v in order]; m=len(order)
    col=[0]*m; cols=[]
    def rec(i,mx):
        if i==m: cols.append(tuple(col)); return
        used={col[y] for y in N[i] if y<i}
        for c in range(min(mx+1,3)+1):
            if c not in used: col[i]=c; rec(i+1,max(mx,c))
    rec(0,-1)
    for c in cols:
        L,comps=analyse(order,N,c)
        ringL=[[L[s][i] for i in range(R)] for s in range(3)]
        good=len(set(c[:R]))==3
        out=[];inn=[]
        for s in range(3):
            for lab in sorted(set(ringL[s])):
                side,comp=comps[s][lab]
                d=list(c)
                for u in comp: d[u]=side[0]+side[1]-d[u]
                L2,_=analyse(order,N,d)
                rL2=[[L2[t][i] for i in range(R)] for t in range(3)]
                i0=next(i for i in range(R) if ringL[s][i]==lab)
                sig2,mv2=canon_sig(d[:R],rL2,(s,rL2[s][i0]))
                good2=len(set(d[:R]))==3
                sig1,mv1=canon_sig(c[:R],ringL,(s,lab))
                if not good: out.append(vid((sig1,mv1)))
                if not good2: inn.append(vid((sig2,mv2)))
        sig0,_=canon_sig(c[:R],ringL); nsig.add((good,sig0))
        key=(tuple(sorted(out)),tuple(sorted(inn)))
        (rows_good if good else rows_bad).add(key)
print("discs",len(D),"signatures bad/good:",sum(1 for g,_ in nsig if not g),sum(1 for g,_ in nsig if g),"variables",len(var),"constraints bad/good",len(rows_bad),len(rows_good))
nv=len(var); Aub=[];bub=[]
r_i=[];c_i=[];v_i=[];k=0
for out,inn in rows_bad:      # -(out - in) <= -1
    for x in out: r_i.append(k);c_i.append(x);v_i.append(-1.0)
    for x in inn: r_i.append(k);c_i.append(x);v_i.append(1.0)
    bub.append(-1.0);k+=1
for out,inn in rows_good:     # in <= 3
    if not inn: continue
    for x in inn: r_i.append(k);c_i.append(x);v_i.append(1.0)
    bub.append(3.0);k+=1
M=sp.csr_matrix((v_i,(r_i,c_i)),shape=(k,nv))
res=linprog(np.zeros(nv),A_ub=M,b_ub=np.array(bub),bounds=(0,None),method='highs')
print("LP status:",res.status,res.message[:60])
pickle.dump((var,rows_bad,rows_good,res.x if res.status==0 else None),open('rule.pkl','wb'))
if res.status==0:
    x=res.x; print("nonzero weights:",int((x>1e-9).sum()),"max weight",x.max())
