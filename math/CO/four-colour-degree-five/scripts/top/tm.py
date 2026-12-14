import itertools, random
from fractions import Fraction
random.seed(5)
cols=list(itertools.product(range(4),repeat=5))
ok=lambda c: all(c[i]!=c[(i+1)%5] for i in range(5))
def fan(i):
    return {c:(1 if ok(c) and c[i]!=c[(i+2)%5] and c[i]!=c[(i+3)%5] else 0) for c in cols}
wheel={c:(1 if ok(c) and len(set(c))==3 else 0) for c in cols}
def M(f,k):
    # new ring vertex at position k stacked over old vertex w at position k
    g={}
    for c in cols:
        if not ok(c): g[c]=0; continue
        s=0
        for cw in range(4):
            if cw in (c[k-1],c[k],c[(k+1)%5]): continue
            d=list(c); d[k]=cw; s+=f[tuple(d)]
        g[c]=s
    return g
def stat(f):
    X3=sum(v for c,v in f.items() if len(set(c))==3); X4=sum(v for c,v in f.items() if len(set(c))==4)
    return X3,X4
worst=None
for trial in range(3000):
    f=random.choice([fan(random.randrange(5)),wheel])
    for step in range(random.randint(1,60)):
        f=M(f,random.randrange(5))
        X3,X4=stat(f)
        if X3+X4==0: break
        r=Fraction(X3,X3+X4)
        if worst is None or r<worst[0]: worst=(r,trial,step,X3,X4)
print("min fraction extendable",worst[0],float(worst[0]),worst[1:3])
