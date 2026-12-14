import itertools, networkx as nx
def embeddings(G):
    """yield (faces) for every twist class; faces = list of vertex-cycles (closed walks), each face once."""
    ok,emb=nx.check_planarity(G)
    rot={v:list(emb.neighbors_cw_order(v)) for v in G.nodes()}
    edges=[tuple(sorted(e)) for e in G.edges()]
    Tr=nx.minimum_spanning_tree(G); tree=set(tuple(sorted(e)) for e in Tr.edges())
    cot=[e for e in edges if e not in tree]
    for bits in itertools.product((0,1),repeat=len(cot)):
        tw={e:0 for e in edges}
        for e,b in zip(cot,bits): tw[e]=b
        seen=set(); orbits=[]
        for (x,y) in edges:
            for (u,v) in ((x,y),(y,x)):
                for o in (1,-1):
                    if (u,v,o) in seen: continue
                    walk=[]; a,b,oo=u,v,o
                    while (a,b,oo) not in seen:
                        seen.add((a,b,oo)); walk.append((a,b))
                        o2=-oo if tw[tuple(sorted((a,b)))] else oo
                        r=rot[b]; i=r.index(a); c=r[(i+o2)%len(r)]
                        a,b,oo=b,c,o2
                    orbits.append(walk)
        yield bits,orbits
if __name__=='__main__':
    G=nx.complete_graph(4)
    for bits,orbits in embeddings(G):
        print(bits,[ [a for a,b in w] for w in orbits])
