import sys, networkx as nx
def tower(k):
    G=nx.Graph(); N=0; rings=[[1+5*j+i for i in range(5)] for j in range(k)]; S=5*k+1
    for i in range(5):
        G.add_edge(N,rings[0][i]); G.add_edge(S,rings[-1][i])
    for j in range(k):
        for i in range(5): G.add_edge(rings[j][i],rings[j][(i+1)%5])
    for j in range(k-1):
        for i in range(5):
            G.add_edge(rings[j][i],rings[j+1][i]); G.add_edge(rings[j][i],rings[j+1][(i+1)%5])
    return G
for k in range(2,int(sys.argv[1])+1):
    G=tower(k); n=G.number_of_nodes()
    ok,emb=nx.check_planarity(G); assert ok and G.number_of_edges()==3*n-6
    print(n,' ; '.join(' '.join(map(str,emb.neighbors_cw_order(v))) for v in range(n)))
