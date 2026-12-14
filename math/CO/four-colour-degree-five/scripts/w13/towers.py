import networkx as nx, sys
def tower(k):
    G=nx.Graph(); N=0; S=1+5*k
    R=[[1+5*r+i for i in range(5)] for r in range(k)]
    for i in range(5):
        G.add_edge(N,R[0][i]); G.add_edge(S,R[-1][i])
        for r in range(k):
            G.add_edge(R[r][i],R[r][(i+1)%5])
        for r in range(k-1):
            G.add_edge(R[r][i],R[r+1][i]); G.add_edge(R[r][i],R[r+1][(i+1)%5])
    return G
for k in range(2,10):
    G=tower(k); ok,emb=nx.check_planarity(G); n=G.number_of_nodes()
    assert ok and G.number_of_edges()==3*n-6
    print(str(n)+" "+",".join("".join(chr(48+y) for y in emb.neighbors_cw_order(v)) for v in range(n)))
