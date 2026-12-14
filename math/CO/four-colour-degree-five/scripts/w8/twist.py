# Sanity check of a restatement: quarter law at a degree-5 vertex  <=>  T(G*) <= 3 T(G),
# G = dual cubic graph, G* = same graph with the pentagon face re-attached in star order.
import sys, itertools, collections, subprocess
import networkx as nx

def count3(n, E):
    inc=[[] for _ in range(n)]
    for i,(a,b) in enumerate(E): inc[a].append(i); inc[b].append(i)
    col=[-1]*len(E)
    def rec(i):
        if i==len(E): return 1
        a,b=E[i]; used={col[j] for j in inc[a]+inc[b] if col[j]>=0}
        s=0
        for c in range(3):
            if c not in used:
                col[i]=c; s+=rec(i+1); col[i]=-1
        return s
    return rec(0)

def check(T, v):
    ok, emb = nx.check_planarity(T)
    ring = list(emb.neighbors_cw_order(v))
    faces=set()
    for a,b in emb.edges():
        faces.add(frozenset(emb.traverse_face(a,b)))
    tri=[f for f in faces if v not in f]
    idx={f:i for i,f in enumerate(tri)}
    ef=collections.defaultdict(list)
    for f in tri:
        for a,b in itertools.combinations(sorted(f),2): ef[(a,b)].append(idx[f])
    E=[]; legs={}
    for (a,b),fs in ef.items():
        if len(fs)==2: E.append((fs[0],fs[1]))
        else:
            k=[i for i in range(5) if {ring[i],ring[(i+1)%5]}=={a,b}][0]; legs[k]=fs[0]
    n=len(tri)
    att=[(legs[k],n+k) for k in range(5)]
    Tp=count3(n+5, E+att+[(n+k,n+(k+1)%5) for k in range(5)])   # pentagon
    Ts=count3(n+5, E+att+[(n+k,n+(k+2)%5) for k in range(5)])   # star
    D=T.copy(); D.remove_node(v); nodes=sorted(D.nodes()); pos={x:i for i,x in enumerate(nodes)}
    col={}; cnt=[0,0]
    def rec(i):
        if i==len(nodes):
            k=len({col[r] for r in ring}); cnt[0 if k==3 else 1]+=1; return
        x=nodes[i]; used={col[y] for y in D[x] if y in col}
        for c in range(4):
            if c not in used:
                col[x]=c; rec(i+1); del col[x]
    rec(0)
    return Tp,Ts,cnt[0],cnt[1]

res=[]
res.append(("icosahedron",)+check(nx.icosahedral_graph(),0))
out=subprocess.run(["/home/claude/bin_plantri","-a","11"],capture_output=True,text=True).stdout.split("\n")
done=0
for line in out:
    if not line.strip(): continue
    n,adj=line.split(" ")
    lists=adj.split(",")
    G=nx.Graph()
    for i,l in enumerate(lists):
        for ch in l: G.add_edge(i,ord(ch)-97)
    for v in G:
        if G.degree(v)==5:
            res.append((line[:14],)+check(G,v)); done+=1; break
    if done>=400: break
bad_eq=sum(1 for r in res if not (4*r[1]==r[3] and 4*r[2]==r[4]))
viol=sum(1 for r in res if r[2]>3*r[1])
tight=sum(1 for r in res if r[2]==3*r[1])
print("cases",len(res),"identity failures",bad_eq,"inequality violations",viol,"tight",tight)
print(res[0])
