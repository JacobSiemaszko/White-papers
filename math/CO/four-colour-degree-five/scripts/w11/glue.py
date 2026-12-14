# Gadget substitution: replace a degree-5 vertex w of a host triangulation by the disc G-u of a gadget triangulation.
import subprocess, itertools, sys
import networkx as nx
def load(n):
    out=subprocess.run(["/home/claude/bin_plantri","-m5","-a",str(n)],capture_output=True,text=True).stdout.split("\n")
    gs=[]
    for line in out:
        if not line.strip(): continue
        adj=[[ord(c)-97 for c in l] for l in line.split(" ")[1].split(",")]
        gs.append(adj)
    return gs
graphs=[]
for n in (12,14,15,16,17): graphs+=load(n)
print("base graphs",len(graphs),file=sys.stderr)
seen=set(); outl=[]
for hi,H in enumerate(graphs):
  for gi,G in enumerate(graphs):
    if gi<hi: pass
    for w in range(len(H)):
      if len(H[w])!=5: continue
      for u in range(len(G)):
        if len(G[u])!=5: continue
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
                        # ring-ring edge of gadget: must already be a ring edge of host
                        if not X.has_edge(A,B): ok=False
                        elif abs(r.index(A[1])-r.index(B[1])) not in (1,4): ok=False
                    else: X.add_edge(A,B)
            if not ok: continue
            if X.number_of_edges()!=3*X.number_of_nodes()-6: continue
            if min(d for _,d in X.degree())<5 or X.number_of_nodes()>31: continue
            h=nx.weisfeiler_lehman_graph_hash(X,iterations=4)
            if h in seen: continue
            seen.add(h)
            pl,emb=nx.check_planarity(X)
            if not pl: continue
            idx={v:i for i,v in enumerate(X.nodes())}
            outl.append(str(len(idx))+" "+",".join("".join(chr(97+idx[y]) for y in emb.neighbors_cw_order(v)) for v in X.nodes()))
open("glued.txt","w").write("\n".join(outl)+"\n")
import collections
print("glued graphs",len(outl),collections.Counter(int(l.split()[0]) for l in outl),file=sys.stderr)
