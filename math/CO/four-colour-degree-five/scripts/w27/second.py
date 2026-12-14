# Second-order test.  T triangulation, u and v vertices of degree 5 at distance >= 3.  Colourings of T - u - v (up to colour permutation) are
# good (G) or bad (B) at u and at v.  With w = 3 (good), -1 (bad):  D2 = sum over colourings of w_u * w_v = 9 N_GG - 3 N_GB - 3 N_BG + N_BB.
# (25 D2 / 25 = Q(T,u) - average_j Q(T/v_j, u); if D2 >= 0 always, the quarter law for T at u follows from the law for the smaller maps T/v_j.)
import sys
from collections import Counter, deque
def parse(line):
    parts=line.split(); n=int(parts[0]); rot=[[ord(ch)-97 for ch in r] for r in parts[1].split(',')]
    return n,rot
def dist(n,rot,s):
    d=[-1]*n; d[s]=0; dq=deque([s])
    while dq:
        x=dq.popleft()
        for y in rot[x]:
            if d[y]<0: d[y]=d[x]+1; dq.append(y)
    return d
def count(n,rot,u,v):
    keep=[x for x in range(n) if x not in (u,v)]
    # order: BFS-ish for pruning
    order=[]; seen=set(); 
    start=rot[u][0]; dq=deque([start]); seen.add(start)
    while dq:
        x=dq.popleft(); order.append(x)
        for y in rot[x]:
            if y not in seen and y not in (u,v): seen.add(y); dq.append(y)
    assert len(order)==len(keep)
    pos={x:i for i,x in enumerate(order)}
    nb=[[pos[y] for y in rot[x] if y not in (u,v) and pos[y]<pos[x]] for x in order]
    ru=[pos[y] for y in rot[u]]; rv=[pos[y] for y in rot[v]]
    m=len(order); col=[-1]*m; res=Counter()
    def rec(i,mx):
        if i==m:
            gu=len({col[x] for x in ru})<=3; gv=len({col[x] for x in rv})<=3
            res[(gu,gv)]+=1; return
        used=0
        for y in nb[i]: used|=1<<col[y]
        for c in range(min(mx+1,3)+1):
            if not (used>>c)&1:
                col[i]=c; rec(i+1,max(mx,c))
        col[i]=-1
    rec(0,-1)
    return res[(True,True)],res[(True,False)],res[(False,True)],res[(False,False)]
tot=Counter(); worst=None
for ln in sys.stdin:
    ln=ln.strip()
    if not ln: continue
    n,rot=parse(ln)
    five=[x for x in range(n) if len(rot[x])==5]
    for i,u in enumerate(five):
        du=dist(n,rot,u)
        for v in five[i+1:]:
            if du[v]<3: continue
            GG,GB,BG,BB=count(n,rot,u,v)
            D2=9*GG-3*GB-3*BG+BB
            tot['pairs']+=1
            tot['D2<0' if D2<0 else ('D2=0' if D2==0 else 'D2>0')]+=1
            # first-order quantities for comparison: Q(T,u)*5 = 3 GG - BG (colourings of T-u = good at v), Q(T,v)*5 = 3 GG - GB
            if D2<0 and (worst is None or D2<worst[0]): worst=(D2,GG,GB,BG,BB,ln,u,v)
print(dict(tot)); print('worst',worst)
