# Shared helpers: disc D = T - v with ring 0..4 (cyclic order), canonical 4-colourings, Kempe classes.
import sys, subprocess
from itertools import combinations
PL='/home/claude/bin_plantri'
def parse(line):
    parts=line.split(); n=int(parts[0])
    rot=[[ord(ch)-97 for ch in r] for r in parts[1].split(',')]
    return n,rot
def graphs(args):
    out=subprocess.run([PL]+args,capture_output=True,text=True).stdout
    for line in out.splitlines():
        if line.strip(): yield line.strip(),parse(line)
def disc(n,rot,v):
    ring=rot[v]
    keep=ring+[u for u in range(n) if u!=v and u not in ring]
    idx={u:i for i,u in enumerate(keep)}; m=len(keep)
    adjs=[set(r) for r in rot]
    N=[sorted(idx[w] for w in adjs[u] if w!=v) for u in keep]
    return m,N,keep
def colourings(m,N):
    cols=[]; col=[-1]*m
    def rec(i,mx):
        if i==m: cols.append(tuple(col)); return
        used={col[u] for u in N[i] if u<i}
        for c in range(min(mx+1,3)+1):
            if c not in used:
                col[i]=c; rec(i+1,max(mx,c)); col[i]=-1
    rec(0,-1); return cols
def canon(c):
    mp={}; out=[]
    for x in c:
        if x not in mp: mp[x]=len(mp)
        out.append(mp[x])
    return tuple(out)
def comp(N,c,a,c1,c2):
    seen={a}; st=[a]
    while st:
        x=st.pop()
        for y in N[x]:
            if y not in seen and (c[y]==c1 or c[y]==c2): seen.add(y); st.append(y)
    return seen
def special(c):
    r=c[:5]
    if len(set(r))!=4: return None
    for j in range(5):
        if r[(j-1)%5]==r[(j+1)%5]: return j
def flip(c,K,c1,c2):
    l=list(c)
    for x in K: l[x]=c1+c2-l[x]
    return tuple(l)
def touch(N,K1,K4):
    if K1&K4: return True
    for x in K1:
        for y in N[x]:
            if y in K4: return True
    return False
class Disc:
    def __init__(s,m,N):
        s.m=m; s.N=N; s.cache={}
    def typ(s,c):
        if c in s.cache: return s.cache[c]
        N=s.N; j=special(c)
        if j is None:
            # good: n_u alone
            r=c[:5]
            u=[t for t in range(5) if r[(t+1)%5]==r[(t+3)%5] and r[(t+2)%5]==r[(t+4)%5]][0]
            a=r[u]; b=r[(u+1)%5]; cc=r[(u+2)%5]; d=6-a-b-cc
            p1=(u+3)%5 in comp(N,c,(u+1)%5,b,d); p2=(u+4)%5 in comp(N,c,(u+2)%5,cc,d)
            res='G'+str(int(p1))+str(int(p2))
            if not p1 and not p2:
                K1=comp(N,c,(u+1)%5,b,d); K4=comp(N,c,(u+4)%5,cc,d)
                res='G00c' if not touch(N,K1,K4) else 'G00i'
            s.cache[c]=res; return res
        n0,n1,n2,n3,n4=[(j+t)%5 for t in range(5)]
        a,b,cc,d=c[n0],c[n1],c[n2],c[n3]
        x1=n2 in comp(N,c,n0,a,cc); x2=n3 in comp(N,c,n0,a,d)
        if not x1 and not x2: r='A'
        elif x1 and not x2: r='B1'
        elif x2 and not x1: r='B2'
        else:
            K1=comp(N,c,n1,b,d); K4=comp(N,c,n4,b,cc)
            if not touch(N,K1,K4): r='Ck'
            else:
                c1=flip(c,K1,b,d); j1=n4 in comp(N,c1,n2,cc,b)
                c4=flip(c,K4,b,cc); j4=n1 in comp(N,c4,n3,d,b)
                r='Cd' if (j1 and j4) else ('Cs' if (j1 or j4) else 'Ci')
        s.cache[c]=r; return r
    def clusters(s,c,p,q):
        """all components of colours {p,q}; returns list of (set, touches_ring)"""
        seen=set(); out=[]
        for x in range(s.m):
            if x in seen or c[x] not in (p,q): continue
            K=comp(s.N,c,x,p,q); seen|=K
            out.append((K,any(y<5 for y in K)))
        return out
    def iota(s,c,p,q):
        l=list(c)
        for K,t in s.clusters(c,p,q):
            if not t:
                for x in K: l[x]=p+q-l[x]
        return tuple(l)
ERRERA_NOTE="Errera-type: built in /home/claude/w3/errera.py"
