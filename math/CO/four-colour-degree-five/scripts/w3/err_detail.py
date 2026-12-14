import sys, itertools
import networkx as nx
# Errera-type graph: N=0, R1=1..5, R2=6..10, R3=11..15, S=16
G=nx.Graph()
R1=[1,2,3,4,5]; R2=[6,7,8,9,10]; R3=[11,12,13,14,15]; N=0; S=16
for i in range(5):
    G.add_edge(N,R1[i]); G.add_edge(S,R3[i])
    G.add_edge(R1[i],R1[(i+1)%5]); G.add_edge(R2[i],R2[(i+1)%5]); G.add_edge(R3[i],R3[(i+1)%5])
    G.add_edge(R1[i],R2[i]); G.add_edge(R1[i],R2[(i+1)%5])
    G.add_edge(R2[i],R3[i]); G.add_edge(R2[i],R3[(i+1)%5])
D=G.copy(); D.remove_node(N)
ring=R1
order=ring+R2+R3+[S]
idx={u:i for i,u in enumerate(order)}; m=len(order)
Nb=[sorted(idx[w] for w in D[u]) for u in order]
cols=[]; col=[-1]*m
def rec(i,mx):
    if i==m: cols.append(tuple(col)); return
    used={col[u] for u in Nb[i] if u<i}
    for c in range(min(mx+1,3)+1):
        if c not in used:
            col[i]=c; rec(i+1,max(mx,c)); col[i]=-1
rec(0,-1)
def comp(c,a,c1,c2):
    seen={a}; st=[a]
    while st:
        x=st.pop()
        for y in Nb[x]:
            if y not in seen and c[y] in (c1,c2): seen.add(y); st.append(y)
    return seen
def special(c):
    r=c[:5]
    if len(set(r))!=4: return None
    for j in range(5):
        if r[(j-1)%5]==r[(j+1)%5]: return j
def typ(c):
    j=special(c)
    x1=((j+2)%5) in comp(c,j,c[j],c[(j+2)%5]); x2=((j+3)%5) in comp(c,j,c[j],c[(j+3)%5])
    return j,x1,x2
def canon(c):
    mp={}; out=[]
    for x in c:
        if x not in mp: mp[x]=len(mp)
        out.append(mp[x])
    return tuple(out)
def phi(c):
    j=special(c); n1=(j+1)%5; n3=(j+3)%5; b=c[n1]; d=c[n3]
    K=comp(c,n1,b,d); c2=list(c)
    for x in K: c2[x]=b+d-c2[x]
    return canon(c2)
L='abcd'
def show(c):
    # rename colours relative to special vertex: ring (a,b,c,d,b)
    j=special(c)
    if j is None: return ''.join(L[x] for x in c)
    mp={c[j]:'a',c[(j+1)%5]:'b',c[(j+2)%5]:'c',c[(j+3)%5]:'d'}
    s=''.join(mp[x] for x in c)
    return 'j=%d R1=%s R2=%s R3=%s S=%s'%(j,s[0:5],s[5:10],s[10:15],s[15])
bad=[c for c in cols if special(c) is not None]
T={c:typ(c) for c in bad}
print('total colourings',len(cols),'bad',len(bad))
def nclusters(c):
    # number of free sigma-clusters: sigma split {col[j],col[j+2]} | rest
    j=special(c); S0={c[j],c[(j+2)%5]}
    seen=set(); free=0
    for v in range(m):
        if v in seen: continue
        cs=S0 if c[v] in S0 else set(range(4))-S0
        cs=list(cs); K=comp(c,v,cs[0],cs[1]); seen|=K
        if not any(u<5 for u in K): free+=1
    return free
C0=[c for c in bad if T[c][0]==0 and T[c][1] and T[c][2]]
B1=[c for c in bad if T[c][0]==0 and T[c][1] and not T[c][2]]
B2=[c for c in bad if T[c][0]==0 and T[c][2] and not T[c][1]]
A0=[c for c in bad if T[c][0]==0 and not T[c][1] and not T[c][2]]
print('special 0: C',len(C0),'B1',len(B1),'B2',len(B2),'A',len(A0))
for name,lst in (('B1',B1),('C',C0),('B2',B2),('A',A0)):
    for c in lst:
        # chain info: follow phi until leaving C
        info=''
        if T[c][1]:
            x=phi(c); steps=1
            while T[x][1] and T[x][2] and steps<25:
                x=phi(x); steps+=1
            info='forward steps to exit C: %s'%(steps if not (T[x][1] and T[x][2]) else 'cycle')
        print(name, show(c), 'free sigma-clusters:',nclusters(c), info)
