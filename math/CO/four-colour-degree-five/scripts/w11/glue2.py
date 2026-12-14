import sys, networkx as nx
def parse(line): return [[ord(c)-97 for c in l] for l in line.split(" ")[1].split(",")]
hosts=[parse(l.strip()) for l in open('hosts.txt') if l.strip()]
err=parse("17 bcdef,afghic,abijd,acjke,adklf,aelmgb,bfmnh,bgnoi,bhopjc,cipkd,djple,ekpqmf,flqng,gmqoh,hnqpi,ioqlkj,lponm")
near=parse(open('/dev/stdin').readline()) if False else None
gadgets=[(err,13)]
seen=set(); out=[]
for H in hosts:
  for G,u in gadgets:
    for w in range(len(H)):
      if len(H[w])!=5: continue
      r=H[w]; s=G[u]
      for k in range(5):
        for sgn in (1,-1):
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
                      if not X.has_edge(A,B) or abs(r.index(A[1])-r.index(B[1])) not in (1,4): ok=False
                  else: X.add_edge(A,B)
          if not ok or X.number_of_edges()!=3*X.number_of_nodes()-6: continue
          h=nx.weisfeiler_lehman_graph_hash(X,iterations=4)
          if h in seen: continue
          seen.add(h); pl,emb=nx.check_planarity(X)
          if not pl: continue
          idx={v:i for i,v in enumerate(X.nodes())}
          out.append(str(len(idx))+" "+",".join("".join(chr(48+idx[y]) for y in emb.neighbors_cw_order(v)) for v in X.nodes()))
open('g37.txt','w').write("\n".join(out)+"\n"); print(len(out),file=sys.stderr)
