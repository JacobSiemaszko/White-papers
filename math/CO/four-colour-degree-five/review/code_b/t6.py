import sys, itertools
from lib import *
from fractions import Fraction
from collections import Counter
st = Counter()
def ff(q,k):
    r=1
    for i in range(k): r*=(q-i)
    return r
def count(D, ringcol, q, removed=frozenset(), collect=False):
    inter = [u for u in D.verts if u not in D.ring and u not in removed]
    col = {u:c for u,c in zip(D.ring, ringcol)}
    for i in range(5):
        if col[D.ring[i]]==col[D.ring[(i+1)%5]]: return [] if collect else 0
    # chords between ring vertices
    for u in D.ring:
        for w in D.nb[u]:
            if w in col and w in D.ring and col[w]==col[u]: return [] if collect else 0
    res=[]; cnt=0
    def rec(i):
        nonlocal cnt
        if i==len(inter):
            cnt+=1
            if collect: res.append(dict(col))
            return
        u=inter[i]
        used={col[w] for w in D.nb[u] if w in col}
        for c in range(q):
            if c not in used:
                col[u]=c; rec(i+1); del col[u]
    rec(0)
    return res if collect else cnt
def pat(kind,j,q=None):
    base = {'B':(0,1,2,3,1),'P':(0,1,2,1,2),'S':(0,1,2,3,4)}[kind]
    return [base[(i-j)%5] for i in range(5)]
def interp(xs, ys, x0):
    tot=Fraction(0)
    for i,(xi,yi) in enumerate(zip(xs,ys)):
        t=Fraction(yi)
        for k,xk in enumerate(xs):
            if k!=i: t*=Fraction(x0-xk, xi-xk)
        tot+=t
    return tot
def ringcounts(D, q, removed=frozenset()):
    B=[count(D,pat('B',j),q,removed) for j in range(5)]
    P=[count(D,pat('P',j),q,removed) for j in range(5)]
    return B,P
def S_at(D, q, removed=frozenset()):
    if q>=5: return count(D,pat('S',0),q,removed)
    ni = D.m-5-len(removed)
    xs=list(range(5,5+ni+1)); ys=[count(D,pat('S',0),x,removed) for x in xs]
    v=interp(xs,ys,q); assert v.denominator==1; return int(v)
def F(D,q,removed=frozenset()):
    B,P=ringcounts(D,q,removed)
    return sum(B)-3*S_at(D,q,removed)
def AO(D,U):
    U=list(U); es=[(a,b) for a,b in D.edges if a in U and b in U]
    n=0
    for bits in itertools.product((0,1),repeat=len(es)):
        out={u:[] for u in U}
        for (a,b),t in zip(es,bits):
            if t: out[a].append(b)
            else: out[b].append(a)
        # acyclic?
        indeg={u:0 for u in U}
        for u in U:
            for w in out[u]: indeg[w]+=1
        stack=[u for u in U if indeg[u]==0]; seen=0
        while stack:
            u=stack.pop(); seen+=1
            for w in out[u]:
                indeg[w]-=1
                if indeg[w]==0: stack.append(w)
        if seen==len(U): n+=1
    return n
def chainjoined(D,cd,u,w,pair):
    return w in D.chain(cd,u,pair)
def analyse(tris,v):
    D=Disc(tris,v)
    if D.d!=5: return
    st['cases']+=1
    inter=[u for u in D.verts if u not in D.ring]
    S4=S_at(D,4)
    B4,P4=ringcounts(D,4)
    for u in range(5):
        if P4[u]!=B4[(u+2)%5]+B4[(u-2)%5]-S4: st['FAIL_fivering_q4']+=1
    if (3*sum(P4)-sum(B4))!=5*(sum(B4)-3*S4): st['FAIL_Q_F']+=1
    for q in (5,6,7):
        B,P=ringcounts(D,q); S=S_at(D,q)
        for u in range(5):
            if P[u]!=B[(u+2)%5]+B[(u-2)%5]-S: st['FAIL_fivering_q%d'%q]+=1
        Fq=sum(B)-3*S
        if Fq<0: st['FAIL_Fneg']+=1
        PT=(q-3)*ff(q,3)*sum(P)+(q-4)*ff(q,4)*sum(B)+(q-5)*ff(q,5)*S
        PD=ff(q,3)*sum(P)+ff(q,4)*sum(B)+ff(q,5)*S
        if (q-2)**2*PT-(q-3)**3*PD != ff(q,4)*(q*q-3*q+1)*Fq: st['FAIL_L5']+=1
        if q<=6:
            lam=0
            for j in range(5):
                for cd in count(D,pat('B',j),q,collect=True):
                    a=D.ring[(j+1)%5]; b=D.ring[(j+4)%5]
                    for e in range(4,q):
                        if chainjoined(D,cd,a,b,{1,e}): lam+=1
            lam*=ff(q,4)
            s2=0
            for cd in count(D,pat('S',0),q,collect=True):
                jn=sum(1 for i in range(5) if chainjoined(D,cd,D.ring[i],D.ring[(i+2)%5],{cd[D.ring[i]],cd[D.ring[(i+2)%5]]}))
                if jn>2: st['FAIL_joined>2']+=1
                s2+=2-jn
            s2*=ff(q,5)
            if ff(q,5)*Fq!=lam+s2: st['FAIL_lambda_identity']+=1
    # independent-set and AO formulas
    F5={}
    tot_ind=0; tot_ao=0
    for r in range(len(inter)+1):
        for U in itertools.combinations(inter,r):
            Uf=frozenset(U)
            indep=all(not(a in Uf and b in Uf) for a,b in D.edges)
            if indep: tot_ind+=F(D,4,Uf)
            tot_ao+=(-1)**r*AO(D,U)*F(D,5,Uf)
    if tot_ind!=F(D,5): st['FAIL_indep']+=1
    if tot_ao!=F(D,4): st['FAIL_AO']+=1
for n in map(int,sys.argv[1:]):
    gs=plantri(n)
    for gi,adj in enumerate(gs):
        if n>=10 and gi%6: continue
        tris=tris_from_rot(adj)
        for v in range(n):
            if len(adj[v])==5: analyse(tris,v)
    print(n,dict(st)); sys.stdout.flush()
