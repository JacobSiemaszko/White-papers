import subprocess, itertools, sys, json
import numpy as np
def parse(line):
    n,adj=line.split(" "); return [[ord(c)-97 for c in l] for l in adj.strip().split(",")]
def comp(adj,col,s,pair,v):
    seen={s}; st=[s]
    while st:
        x=st.pop()
        for y in adj[x]:
            if y!=v and y not in seen and col[y] in pair: seen.add(y); st.append(y)
    return seen
def colourings(adj,v):
    n=len(adj); order=[x for x in range(n) if x!=v]; col=[-1]*n
    def rec(i):
        if i==len(order): yield list(col); return
        x=order[i]; used={col[y] for y in adj[x] if y!=v and col[y]>=0}
        for c in range(4):
            if c not in used:
                col[x]=c; yield from rec(i+1)
        col[x]=-1
    yield from rec(0)
def search(n):
    out=subprocess.run(["/home/claude/bin_plantri","-a",str(n)],capture_output=True,text=True).stdout.split("\n")
    for line in out:
        if not line.strip(): continue
        adj=parse(line)
        if min(len(a) for a in adj)<4: continue
        for v in range(len(adj)):
            if len(adj[v])!=5: continue
            ring=adj[v]
            for col in colourings(adj,v):
                rc=[col[r] for r in ring]
                if len(set(rc))!=4: continue
                j=[k for k in range(5) if rc[(k+1)%5]==rc[(k+4)%5]][0]
                if j!=0 or rc[0]!=0 or rc[1]!=1 or rc[2]!=2: continue   # normalise: ring a,b,c,d,b from ring[0]
                a,b,c,d=rc[0],rc[1],rc[2],rc[3]
                if ring[2] not in comp(adj,col,ring[0],{a,c},v): continue
                if ring[3] not in comp(adj,col,ring[0],{a,d},v): continue
                K1=comp(adj,col,ring[1],{b,d},v); K4=comp(adj,col,ring[4],{b,c},v)
                if K1&K4: continue
                clash=[(x,y) for x in K1 if col[x]==d for y in adj[x] if y in K4 and col[y]==c]
                if clash:
                    return dict(line=line.strip(),v=v,col=col,K1=sorted(K1),K4=sorted(K4),clash=clash,
                                ac=sorted(comp(adj,col,ring[0],{a,c},v)),ad=sorted(comp(adj,col,ring[0],{a,d},v)))
    return None
for n in range(9,14):
    r=search(n)
    print(n, r is not None, flush=True)
    if r: json.dump(r,open("ex.json","w")); print(r); break
