import json, numpy as np, itertools, math
r=json.load(open("ex.json")); adj=[[ord(c)-97 for c in l] for l in r["line"].split(" ")[1].split(",")]
n=len(adj); v=r["v"]
faces=set()
for x in range(n):
    d=len(adj[x])
    for k in range(d):
        y,z=adj[x][k],adj[x][(k+1)%d]
        faces.add(frozenset((x,y,z)))
best=None
for f in faces:
    if v in f: continue
    f=sorted(f); pos={f[0]:(0,0),f[1]:(1,0),f[2]:(0.5,0.9)}
    inner=[x for x in range(n) if x not in pos]; idx={x:i for i,x in enumerate(inner)}
    A=np.zeros((len(inner),len(inner))); bx=np.zeros(len(inner)); by=np.zeros(len(inner))
    for x in inner:
        A[idx[x],idx[x]]=len(adj[x])
        for y in adj[x]:
            if y in idx: A[idx[x],idx[y]]-=1
            else: bx[idx[x]]+=pos[y][0]; by[idx[x]]+=pos[y][1]
    X=np.linalg.solve(A,bx); Y=np.linalg.solve(A,by)
    P=dict(pos); 
    for x in inner: P[x]=(X[idx[x]],Y[idx[x]])
    md=min(math.dist(P[a],P[b]) for a,b in itertools.combinations(range(n),2))
    if best is None or md>best[0]: best=(md,f,P)
md,f,P=best
print("outer",f,"mindist",round(md,3))
xs=[P[i][0] for i in range(n)]; ys=[P[i][1] for i in range(n)]
W,H=300,250
pts=[[round((P[i][0]-min(xs))/(max(xs)-min(xs))*W),round(H-(P[i][1]-min(ys))/(max(ys)-min(ys))*H)] for i in range(n)]
edges=sorted({(min(a,b),max(a,b)) for a in range(n) for b in adj[a]})
print("pts",pts); print("edges",edges); print("col",r["col"]); print("ring",adj[v])
