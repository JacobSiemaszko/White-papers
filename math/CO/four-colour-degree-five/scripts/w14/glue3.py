import sys, networkx as nx, random
def parse(line,base): return [[ord(c)-base for c in l] for l in line.strip().split(" ")[1].split(",")]
hosts=[parse(l,48) for l in open('/home/claude/w11/g37.txt') if l.strip()]
err=parse("17 bcdef,afghic,abijd,acjke,adklf,aelmgb,bfmnh,bgnoi,bhopjc,cipkd,djple,ekpqmf,flqng,gmqoh,hnqpi,ioqlkj,lponm",97)
random.seed(1); random.shuffle(hosts)
out=[]; seen=set()
for H in hosts[:12]:
    G,u=err,13
    ws=[w for w in range(len(H)) if len(H[w])==5]; random.shuffle(ws)
    for w in ws[:2]:
        r=H[w]; s=G[u]; k=0; sgn=1
        mp={s[i]:('h',r[(k+sgn*i)%5]) for i in range(5)}
        X=nx.Graph()
        for a in range(len(H)):
            if a==w: continue
            for b in H[a]:
                if b!=w: X.add_edge(('h',a),('h',b))
        ok=True
        for a in range(len(G)):
            if a==u: continue
            for b in G[a]:
                if b==u: continue
                A=mp.get(a,('g',a)); B=mp.get(b,('g',b))
                if A[0]=='h' and B[0]=='h':
                    if not X.has_edge(A,B): ok=False
                else: X.add_edge(A,B)
        if not ok or X.number_of_edges()!=3*X.number_of_nodes()-6: continue
        pl,emb=nx.check_planarity(X); idx={v:i for i,v in enumerate(X.nodes())}
        out.append(str(len(idx))+" "+",".join("".join(chr(48+idx[y]) for y in emb.neighbors_cw_order(v)) for v in X.nodes()))
open('g47.txt','w').write("\n".join(out)+"\n"); print(len(out))
