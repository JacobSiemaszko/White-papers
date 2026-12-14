# Heawood-sign graded good/bad counts at degree-5 vertices.
import sys, subprocess, itertools
from collections import Counter
from itertools import permutations

def perm_sign(p):
    s=1
    p=list(p)
    for i in range(len(p)):
        for j in range(i+1,len(p)):
            if p[i]>p[j]: s=-s
    return s
SG={}
for p in permutations(range(4)):
    SG[p[:3]]=perm_sign(p)

def parse(line):
    parts=line.split()
    n=int(parts[0]); rows=parts[1].split(',')
    rot=[[ord(ch)-97 for ch in r] for r in rows]
    return n,rot

def faces(n,rot):
    # face tracing: directed edge (u,w) -> next (w, x) where x = neighbour of w following u in rot[w]
    pos=[{w:i for i,w in enumerate(r)} for r in rot]
    seen=set(); F=[]
    for u in range(n):
        for w in rot[u]:
            if (u,w) in seen: continue
            f=[];a,b=u,w
            while (a,b) not in seen:
                seen.add((a,b)); f.append(a)
                i=pos[b][a]; x=rot[b][(i+1)%len(rot[b])]
                a,b=b,x
            F.append(tuple(f))
    return F

def colourings(order,adj):
    # all proper 4-colourings of induced graph on 'order', canonical in first-use order; returns list of dict
    m=len(order); idx={v:i for i,v in enumerate(order)}
    nb=[[idx[w] for w in adj[v] if w in idx and idx[w]<i] for i,v in enumerate(order)]
    col=[0]*m; out=[]
    def rec(i,mx):
        if i==m:
            out.append(tuple(col)); return
        used=set(col[j] for j in nb[i])
        for c in range(min(mx+1,3)+1):
            if c not in used:
                col[i]=c; rec(i+1,max(mx,c))
    rec(0,-1)
    return out,idx

def analyse(n,rot,v):
    ring=rot[v]; K=len(ring)
    adj=[set(r) for r in rot]
    # order: ring first then others by connectivity
    order=list(ring); seen=set(order)|{v}
    while len(order)<n-1:
        best=max((x for x in range(n) if x not in seen), key=lambda x: sum(1 for y in order if y in adj[x]))
        order.append(best); seen.add(best)
    cols,idx=colourings(order,adj)
    F=[f for f in faces(n,rot) if v not in f]
    assert all(len(f)==3 for f in F)
    Fi=[tuple(idx[x] for x in f) for f in F]
    G=Counter(); B=Counter()
    for c in cols:
        g=sum(SG[(c[a],c[b],c[d])] for a,b,d in Fi)
        good = len(set(c[:K]))<=3
        (G if good else B)[g]+=1
    # symmetrise (all 24 perms): 12*(X(z)+X(1/z)); report canonical-symmetrised /12
    def sym(X):
        Y=Counter()
        for k,val in X.items():
            Y[k]+=val; Y[-k]+=val
        return Y
    return sym(G),sym(B)

def mul3(G):
    Y=Counter()
    for k,val in G.items():
        for s in (-2,0,2): Y[k+s]+=val
    return Y

if __name__=='__main__':
    N=int(sys.argv[1]); deg=int(sys.argv[2]) if len(sys.argv)>2 else 5
    out=subprocess.run(['/home/claude/bin_plantri','-a',str(N)],capture_output=True,text=True).stdout
    cases=0; neg=0; shown=0; neg3=0
    for line in out.splitlines():
        if not line.strip(): continue
        n,rot=parse(line)
        for v in range(n):
            if len(rot[v])!=deg: continue
            G,B=analyse(n,rot,v)
            cases+=1
            D=mul3(G); 
            for k,val in B.items(): D[k]-=val
            mn=min(D.values()) if D else 0
            if mn<0: neg+=1
            if shown<12 or (mn<0 and shown<30):
                shown+=1
                ks=sorted(set(G)|set(B)|set(D))
                print(line.strip(),'v=',chr(97+v))
                print('  k   :',[k for k in ks if k>=0])
                print('  G   :',[G[k] for k in ks if k>=0])
                print('  B   :',[B[k] for k in ks if k>=0])
                print('  [3]G-B:',[D[k] for k in ks if k>=0])
    print('cases',cases,'with negative coefficient in [3]G-B:',neg)
