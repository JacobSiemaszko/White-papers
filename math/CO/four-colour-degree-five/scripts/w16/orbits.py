# Orbits of the two particle moves (pure arc swaps in the dual) on the 4-colourings of D = T - v, v of degree 5.
# Each colouring (up to colour permutation) has exactly two moves (one per singleton leg) -> the move graph is a union of cycles.
import sys; sys.path.insert(0,'/home/claude/w4')
from lib import parse, canon
from collections import defaultdict
def setup(line,v,base=97):
    parts=line.split(); n=int(parts[0]); rot=[[ord(ch)-base for ch in r] for r in parts[1].split(',')]
    ring=rot[v]; keep=ring+[u for u in range(n) if u!=v and u not in ring]; idx={u:i for i,u in enumerate(keep)}; m=len(keep)
    N=[sorted(idx[w] for w in rot[u] if w!=v) for u in keep]
    faces=set()
    for u in range(n):
        if u==v: continue
        r=rot[u]
        for k in range(len(r)):
            w,x=r[k],r[(k+1)%len(r)]
            if v in (w,x): continue
            faces.add(frozenset((idx[u],idx[w],idx[x])))
    faces=[tuple(sorted(f)) for f in faces]
    ef=defaultdict(list)
    for fi,f in enumerate(faces):
        for a,b in ((f[0],f[1]),(f[0],f[2]),(f[1],f[2])): ef[(a,b)].append(fi)
    return m,N,faces,ef
def colourings(m,N):
    cols=[]; col=[-1]*m
    def rec(i,mx):
        if i==m: cols.append(tuple(col)); return
        used={col[u] for u in N[i] if u<i}
        for c in range(min(mx+1,3)+1):
            if c not in used: col[i]=c; rec(i+1,max(mx,c)); col[i]=-1
    rec(0,-1); return cols
class D5:
    def __init__(s,line,v,base=97):
        s.m,s.N,s.faces,s.ef=setup(line,v,base); s.cols=colourings(s.m,s.N); s.index={c:i for i,c in enumerate(s.cols)}
    def legs(s,c):
        return [c[i]^c[(i+1)%5] for i in range(5)]
    def info(s,c):
        L=s.legs(c); x=max(set(L),key=L.count); sing=[i for i in range(5) if L[i]!=x]
        d=(sing[1]-sing[0])%5
        if d in (1,4):   # good: class P_u, u = ring vertex between the two singleton legs
            u=sing[1] if d==1 else sing[0]; return ('P',u,sing,x)
        j=(sing[0]-1)%5 if d==2 else (sing[1]-1)%5   # bad: singletons e_{j+1}, e_{j+3}
        return ('B',j,sing,x)
    def arc(s,c,i):
        """dual arc starting at leg i (ring edge n_i n_{i+1}) in the system {x, colour of leg i}; returns (crossed edges, end leg)"""
        L=s.legs(c); x=max(set(L),key=L.count); sc=L[i]; want=x if sc!=x else None
        a,b=sorted((i,(i+1)%5)); crossed=[(a,b)]; f=s.ef[(a,b)][0]; cur=(a,b); nxt=x if sc!=x else None
        col_now=sc
        while True:
            other=x if col_now!=x else sc
            F=s.faces[f]; e=None
            for p,q in ((F[0],F[1]),(F[0],F[2]),(F[1],F[2])):
                if (p,q)!=cur and (c[p]^c[q])==other: e=(p,q)
            crossed.append(e); col_now=other
            fl=s.ef[e]
            if len(fl)==1:   # ring edge
                p,q=e; leg=p if (q-p)==1 else q   # edge (p,p+1) -> leg p ; edge (0,4) -> leg 4
                return crossed,leg
            f=fl[0] if fl[1]==f else fl[1]; cur=e
    def move(s,c,i):
        """swap the arc starting at singleton leg i; returns canonical colouring and the end leg"""
        L=s.legs(c); x=max(set(L),key=L.count); t=x^L[i]
        crossed,leg=s.arc(c,i); cr=set(crossed)
        S={(i+1)%5}; st=[(i+1)%5]
        while st:
            u=st.pop()
            for w in s.N[u]:
                if w not in S and (min(u,w),max(u,w)) not in cr: S.add(w); st.append(w)
        l=list(c)
        for u in S: l[u]^=t
        return canon(tuple(l)),leg
    def typ(s,c):
        k,j,sing,x=s.info(c); res=[]
        for i in sing:
            c2,leg=s.move(c,i); res.append(s.info(c2)[0])
        if k=='B': return {0:'C',1:'B',2:'A'}[res.count('P')]
        return {0:'G2',1:'G1',2:'G0'}[res.count('B')]
    def orbits(s):
        seen=set(); out=[]
        for c in s.cols:
            if c in seen: continue
            orb=[c]; seen.add(c); prev=None; cur=c
            k,j,sing,x=s.info(cur); nxt,_=s.move(cur,sing[0])
            # walk: alternate; an unlabelled orbit is a cycle in the 2-regular multigraph
            path=[c]; cur=c; came=None
            while True:
                k,j,sing,x=s.info(cur)
                nb=[s.move(cur,i)[0] for i in sing]
                if came is None: nx=nb[0]
                else:
                    # leave by the edge we did not arrive by (if both neighbours equal, either)
                    nx=nb[1] if nb[0]==came and not (nb[0]==nb[1] and len(path)>1 and False) else nb[0]
                    if nb[0]==nb[1]: nx=nb[0]
                    elif nb[0]==came: nx=nb[1]
                    elif nb[1]==came: nx=nb[0]
                came=cur; cur=nx
                if cur==c: break
                if cur in seen and cur!=c:
                    break
                seen.add(cur); path.append(cur)
            out.append(path)
        return out
if __name__=="__main__":
    line=sys.argv[1]; v=int(sys.argv[2]); base=int(sys.argv[3]) if len(sys.argv)>3 else 97
    d=D5(line,v,base); orbs=d.orbits()
    tot={'A':0,'B':0,'C':0,'G0':0,'G1':0,'G2':0}
    print("colourings",len(d.cols),"orbits",len(orbs))
    rows=defaultdict(int)
    for o in orbs:
        ty=[d.typ(c) for c in o]; good=sum(t[0]=='G' for t in ty); bad=len(o)-good
        for t in ty: tot[t]+=1
        seq=''.join({'A':'a','B':'b','C':'c','G0':'0','G1':'1','G2':'2'}[t] for t in ty)
        # rotate to canonical cyclic form
        best=min(min(seq[i:]+seq[:i] for i in range(len(seq))),min(seq[::-1][i:]+seq[::-1][:i] for i in range(len(seq))))
        rows[(len(o),good,bad,best)]+=1
    print(tot)
    for (ln,g,b,seq),cnt in sorted(rows.items()):
        print(f"  x{cnt}: length {ln} good {g} bad {b}  Q~_O = {(3*g-b)/5:+.1f}   {seq}")
    print("sum Q~ =",sum((3*g-b)*cnt for (ln,g,b,seq),cnt in rows.items())/5)
