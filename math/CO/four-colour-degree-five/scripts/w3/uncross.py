# For double jumpers (locked colourings that stay locked under both single Kempe recolourings):
# apply single interior rho-flips ({a,b}- or {c,d}-clusters not touching the ring) and record result types.
# Test whether double jumpers can be matched injectively into A-type and repairable-C colourings via such flips.
import sys, subprocess
from collections import Counter
import networkx as nx

def parse(line):
    parts=line.split(); n=int(parts[0])
    rot=[[ord(ch)-97 for ch in r] for r in parts[1].split(',')]
    return n,rot

def analyse(n,rot,v):
    ring=rot[v]
    keep=ring+[u for u in range(n) if u!=v and u not in ring]
    idx={u:i for i,u in enumerate(keep)}; m=len(keep)
    adjs=[set(r) for r in rot]
    N=[sorted(idx[w] for w in adjs[u] if w!=v) for u in keep]
    cols=[]; col=[-1]*m
    def rec(i,mx):
        if i==m: cols.append(tuple(col)); return
        used={col[u] for u in N[i] if u<i}
        for c in range(min(mx+1,3)+1):
            if c not in used:
                col[i]=c; rec(i+1,max(mx,c)); col[i]=-1
    rec(0,-1)
    def comp(c,a,c1,c2):
        seen={a}; st=[a]
        while st:
            x=st.pop()
            for y in N[x]:
                if y not in seen and (c[y]==c1 or c[y]==c2): seen.add(y); st.append(y)
        return seen
    def canon(c):
        mp={}; out=[]
        for x in c:
            if x not in mp: mp[x]=len(mp)
            out.append(mp[x])
        return tuple(out)
    def special(c):
        r=c[:5]
        if len(set(r))!=4: return None
        for j in range(5):
            if r[(j-1)%5]==r[(j+1)%5]: return j
    def flip(c,K,c1,c2):
        c2l=list(c)
        for x in K: c2l[x]=c1+c2-c2l[x]
        return tuple(c2l)
    def touch(K1,K4):
        if K1&K4: return True
        for x in K1:
            for y in N[x]:
                if y in K4: return True
        return False
    cache={}
    def typ(c):
        if c in cache: return cache[c]
        j=special(c); n0,n1,n2,n3,n4=[(j+t)%5 for t in range(5)]
        a,b,cc,d=c[n0],c[n1],c[n2],c[n3]
        x1=n2 in comp(c,n0,a,cc); x2=n3 in comp(c,n0,a,d)
        if not x1 and not x2: r='A'
        elif x1 and not x2: r='B'
        elif x2 and not x1: r='B'
        else:
            K1=comp(c,n1,b,d); K4=comp(c,n4,b,cc)
            if not touch(K1,K4): r='Ck'
            else:
                c1=flip(c,K1,b,d); j1=n4 in comp(c1,n2,cc,b)
                c4=flip(c,K4,b,cc); j4=n1 in comp(c4,n3,d,b)
                r='Cdouble' if (j1 and j4) else ('Csingle' if (j1 or j4) else 'Ciso')
        cache[c]=r; return r
    bad=[c for c in cols if special(c) is not None]
    doubles=[c for c in bad if typ(c)=='Cdouble']
    if not doubles: return None
    G=nx.Graph(); res=Counter(); none=0
    for c in doubles:
        j=special(c); n0,n1,n2,n3,n4=[(j+t)%5 for t in range(5)]
        a,b,cc,d=c[n0],c[n1],c[n2],c[n3]
        seen=set(); targets=set()
        for x in range(5,m):
            if x in seen: continue
            pair=(a,b) if c[x] in (a,b) else (cc,d)
            K=comp(c,x,pair[0],pair[1]); seen|=K
            if any(y<5 for y in K): continue
            c2=flip(c,K,pair[0],pair[1])
            t=typ(c2); res[(('ab' if pair==(a,b) else 'cd'),t)]+=1
            if t in ('A','Ck'): targets.add(c2)
        if not targets: none+=1
        for t in targets: G.add_edge(('d',canon(c)),('t',canon(t)))
        G.add_node(('d',canon(c)))
    top=[x for x in G.nodes() if x[0]=='d']
    M=nx.bipartite.maximum_matching(G,top_nodes=top) if G.number_of_edges() else {}
    matched=sum(1 for x in top if x in M)
    return len(doubles),matched,none,res

if __name__=='__main__':
    args=sys.argv[1:]
    out=subprocess.run(['/home/claude/bin_plantri']+args,capture_output=True,text=True).stdout
    tot=Counter(); cases=0; D=0; Mt=0; NoT=0; unsat=0; shown=0
    for line in out.splitlines():
        if not line.strip(): continue
        n,rot=parse(line)
        for v in range(n):
            if len(rot[v])!=5: continue
            r=analyse(n,rot,v)
            if r is None: continue
            d,mt,none,res=r; cases+=1; D+=d; Mt+=mt; NoT+=none; tot+=res
            if mt<d:
                unsat+=1
                if shown<3: shown+=1; print('unsaturated: doubles',d,'matched',mt,'no-target',none,line.strip(),chr(97+v))
    print('args',args,'cases with double jumpers',cases,'total doubles',D,'matched into A or Ck by one rho-flip',Mt,'doubles with no A/Ck target',NoT,'cases not saturated',unsat)
    print('  flip results by (cluster type, result type):',sorted(tot.items()))
