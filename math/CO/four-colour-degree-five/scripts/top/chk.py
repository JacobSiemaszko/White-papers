import itertools
V=[1,2,3]
def ext(x):
    k=len(x);n=0
    for e in itertools.product(V,repeat=k):
        if all(len({e[i-1],e[i],x[i]})==3 for i in range(k)): n+=1
    return n
def formula(x):
    s=0;S={0}
    for v in x[:-1]:
        s^=v;S.add(s)
    return 4-len(S)
for k in range(2,8):
    ok=True
    for x in itertools.product(V,repeat=k):
        t=0
        for v in x:t^=v
        if t: 
            assert ext(x)==0; continue
        ok&= ext(x)==formula(x)
    print(k,ok)
# pentagon classes
from collections import Counter
c=Counter()
for x in itertools.product(V,repeat=5):
    t=0
    for v in x:t^=v
    if t: continue
    cnt=Counter(x); sing=[i for i in range(5) if cnt[x[i]]==1]
    adj=(sing[1]-sing[0])%5 in(1,4)
    c[(adj,ext(x))]+=1
print(c)
