import sys, itertools, networkx as nx
line="17 bcdef,afghijc,abjklmd,acme,admnogf,aegb,bfeoh,bgopqi,bhqkj,bikc,cjiql,ckqpnm,clned,emlpo,enphg,honlq,hplki"
rot=[[ord(ch)-97 for ch in r] for r in line.split()[1].split(',')]
def ico_minus_edge():
    G=nx.Graph()
    for i in range(1,6):
        G.add_edge(0,i); G.add_edge(i,i%5+1); G.add_edge(i,5+i); G.add_edge(i,5+i%5+1)
        G.add_edge(5+i,5+i%5+1); G.add_edge(11,5+i)
    G.remove_edge(0,1)
    return G,[0,2,1,5]
def build(orient):
    G=nx.Graph()
    for u,r in enumerate(rot):
        for w in r: G.add_edge(u,w)
    nxt=17
    for x,o in zip([3,5,9],orient):
        ring=rot[x][:]            # cyclic order of neighbours
        if o: ring=ring[1:]+ring[:1]
        G.remove_node(x)
        H,b=ico_minus_edge()
        mp={b[i]:ring[i] for i in range(4)}
        for u in H.nodes():
            if u not in mp: mp[u]=nxt; nxt+=1
        for u,w in H.edges(): G.add_edge(mp[u],mp[w])
    # relabel to 0..n-1
    nodes=sorted(G.nodes()); idx={u:i for i,u in enumerate(nodes)}
    G=nx.relabel_nodes(G,idx)
    ok,emb=nx.check_planarity(G); assert ok
    n=G.number_of_nodes()
    assert G.number_of_edges()==3*n-6
    return n,[list(emb.neighbors_cw_order(v)) for v in range(n)],idx
for orient in itertools.product((0,1),repeat=3):
    n,r,idx=build(orient)
    degs=sorted(len(x) for x in r)
    sys.stderr.write('orient %s n=%d mindeg=%d target vertex p -> %d\n'%(orient,n,degs[0],idx[15]))
    print(n,' ; '.join(' '.join(map(str,x)) for x in r))
