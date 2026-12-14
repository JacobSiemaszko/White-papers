import random, itertools, sys
from collections import defaultdict
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def rand_tri(n,flips):
    F={frozenset(t) for t in itertools.combinations(range(4),3)}
    for v in range(4,n):
        f=random.choice(list(F)); F.remove(f); a,b,c=f
        F|={frozenset((a,b,v)),frozenset((a,c,v)),frozenset((b,c,v))}
    for _ in range(flips):
        f=random.choice(list(F)); a,b=random.sample(list(f),2)
        fs=[g for g in F if a in g and b in g]
        if len(fs)!=2: continue
        c=next(iter(fs[0]-{a,b})); d=next(iter(fs[1]-{a,b}))
        if any(c in g and d in g for g in F): continue
        dega=sum(1 for g in F if a in g); degb=sum(1 for g in F if b in g)
        if dega<4 or degb<4: continue
        F-=set(fs); F|={frozenset((a,c,d)),frozenset((b,c,d))}
    return F
def adj(F):
    A=defaultdict(set)
    for f in F:
        for x in f: A[x]|=f-{x}
    return A
def ring(F,v):
    fs=[f-{v} for f in F if v in f]
    nb=defaultdict(list)
    for e in fs:
        a,b=e; nb[a].append(b); nb[b].append(a)
    s=next(iter(nb)); r=[s]; p=None
    while True:
        nx=[x for x in nb[r[-1]] if x!=p]
        p=r[-1]; x=nx[0]
        if x==s: break
        r.append(x)
    return r
def count(A,v,r):
    # count 4-colourings of T-v by ring pattern
    order=list(r); seen=set(r)|{v}
    while True:
        cand=[x for x in A if x not in seen]
        if not cand: break
        x=max(cand,key=lambda y:len(A[y]&set(order))); order.append(x); seen.add(x)
    col={}; tally=defaultdict(int)
    def rec(i):
        if i==len(order):
            tally[tuple(col[x] for x in r)]+=1; return
        x=order[i]; used={col[y] for y in A[x] if y in col}
        for c in range(4):
            if c not in used:
                col[x]=c; rec(i+1); del col[x]
    rec(0)
    P=[0]*5;B=[0]*5
    for pat,k in tally.items():
        from collections import Counter
        cn=Counter(pat)
        if len(cn)==3:
            u=[i for i in range(5) if cn[pat[i]]==1][0]; P[u]+=k
        else:
            i=[i for i in range(5) if cn[pat[i]]==2][0]
            j=[x for x in range(5) if cn[pat[x]]==2][1]
            mid=(i+1)%5 if (i+2)%5==j else (j+1)%5
            B[mid]+=k
    return [p//24 for p in P],[b//24 for b in B]
res=[]
for trial in range(int(sys.argv[2])):
    n=random.randint(7,19)
    F=rand_tri(n,40*n); A=adj(F)
    tri3=sum(1 for a,b,c in itertools.combinations(range(n),3) if b in A[a] and c in A[a] and c in A[b])
    conn4=(tri3==len(F))
    for v in range(n):
        if len(A[v])!=5: continue
        r=ring(F,v); P,B=count(A,v,r)
        al={P[u]-B[(u+2)%5]-B[(u-2)%5] for u in range(5)}
        res.append((n,conn4,min(len(A[x]) for x in A),P,B,al))
bad=[x for x in res if len(x[5])!=1]
print("samples",len(res),"identity violations",len(bad))
def ratio(x): 
    sp,sb=sum(x[3]),sum(x[4]); return (sp/sb if sb else 99)
for name,sel in (("all",res),("4conn",[x for x in res if x[1]]),("4conn,mindeg5",[x for x in res if x[1] and x[2]>=5])):
    if not sel: print(name,"none"); continue
    m=min(sel,key=ratio); print(name,len(sel),"min sumP/sumB",round(ratio(m),3),m)
    # all B positive cases
    s2=[x for x in sel if min(x[4])>0]
    if s2:
        m=min(s2,key=ratio); print("  allB>0:",len(s2),"min",round(ratio(m),3),m)
        m=min(s2,key=lambda x:list(x[5])[0]/sum(x[4])); print("  min alpha/sumB",round(list(m[5])[0]/sum(m[4]),3),m)
import pickle; pickle.dump(res,open(f"res{sys.argv[1]}.pkl","wb"))
