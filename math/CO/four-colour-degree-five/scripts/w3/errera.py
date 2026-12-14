import sys
import networkx as nx
sys.argv=[sys.argv[0]]
from chains import analyse
# candidate "Errera-like" graph: poles N,S; rings R1,R2,R3 of 5; antiprism bands R1-R2, R2-R3
G=nx.Graph()
N,S=0,16
R1=[1,2,3,4,5]; R2=[6,7,8,9,10]; R3=[11,12,13,14,15]
for i in range(5):
    G.add_edge(N,R1[i]); G.add_edge(S,R3[i])
    G.add_edge(R1[i],R1[(i+1)%5]); G.add_edge(R2[i],R2[(i+1)%5]); G.add_edge(R3[i],R3[(i+1)%5])
    G.add_edge(R1[i],R2[i]); G.add_edge(R1[i],R2[(i+1)%5])
    G.add_edge(R2[i],R3[i]); G.add_edge(R2[i],R3[(i+1)%5])
print(G.number_of_nodes(),G.number_of_edges(),sorted(d for _,d in G.degree()))
ok,emb=nx.check_planarity(G)
rot=[list(emb.neighbors_cw_order(v)) for v in range(17)]
for v in [0,1,11]:
    A,b1,b2,C,lens,cyc=analyse(17,rot,v)
    print('v=%d deg=%d A=%d B=%d C=%d chains=%s cycles=%s'%(v,len(rot[v]),A,b1+b2,C,sorted(lens),cyc))
