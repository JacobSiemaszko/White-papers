# Heawood total H(c) = sum over triangles of the orientation sign of the colouring, for fully labelled colourings (no canonisation),
# and its change mod 8 under the particle moves. Checks the rule  dH = 2*nu (mod 8)  with nu determined by the kinematics.
import sys, subprocess
from collections import defaultdict, Counter
from itertools import permutations
def perm_sign(p):
    s=1; p=list(p)
    for i in range(len(p)):
        while p[i]!=i:
            j=p[i]; p[i],p[j]=p[j],p[i]; s=-s
    return s
def tri_sign(c1,c2,c3):
    m=({0,1,2,3}-{c1,c2,c3}).pop(); return perm_sign((c1,c2,c3,m))
class DD:
    def __init__(s,line,v,base=97):
        parts=line.split(); n=int(parts[0]); rot=[[ord(ch)-base for ch in r] for r in parts[1].split(',')]
        ring=rot[v]; keep=ring+[u for u in range(n) if u!=v and u not in ring]; idx={u:i for i,u in enumerate(keep)}; s.m=len(keep)
        s.N=[sorted(idx[w] for w in rot[u] if w!=v) for u in keep]
        tris={}
        for u in range(n):
            if u==v: continue
            r=rot[u]
            for k in range(len(r)):
                w,x=r[k],r[(k+1)%len(r)]
                if v in (w,x): continue
                t=(idx[u],idx[w],idx[x]); key=frozenset(t)
                # normalise cyclic rotation so smallest first
                i=t.index(min(t)); t=t[i:]+t[:i]
                if key in tris: assert tris[key]==t, "inconsistent orientation"
                tris[key]=t
        s.tris=list(tris.values())
        s.ef=defaultdict(list)
        for fi,f in enumerate(s.tris):
            for a,b in ((f[0],f[1]),(f[1],f[2]),(f[0],f[2])): s.ef[(min(a,b),max(a,b))].append(fi)
        s.cols=[]; col=[-1]*s.m
        def rec(i,mx):
            if i==s.m: s.cols.append(tuple(col)); return
            used={col[u] for u in s.N[i] if u<i}
            for c in range(min(mx+1,3)+1):
                if c not in used: col[i]=c; rec(i+1,max(mx,c)); col[i]=-1
        rec(0,-1)
    def H(s,c): return sum(tri_sign(c[a],c[b],c[d]) for a,b,d in s.tris)
    def legs(s,c): return [c[i]^c[(i+1)%5] for i in range(5)]
    def move(s,c,i):
        L=s.legs(c); x=max(set(L),key=L.count); sc=L[i]; t=x^sc
        a,b=sorted((i,(i+1)%5)); cur=(a,b); f=s.ef[cur][0]; crossed={cur}; col_now=sc
        while True:
            other=x if col_now!=x else sc; F=s.tris[f]; e=None
            for p,q in ((F[0],F[1]),(F[1],F[2]),(F[0],F[2])):
                p,q=min(p,q),max(p,q)
                if (p,q)!=cur and (c[p]^c[q])==other: e=(p,q)
            crossed.add(e); col_now=other; fl=s.ef[e]
            if len(fl)==1:
                p,q=e; leg=p if q-p==1 else q; break
            f=fl[0] if fl[1]==f else fl[1]; cur=e
        # small side: the side with fewer ring vertices
        S={(i+1)%5}; st=[(i+1)%5]
        while st:
            u=st.pop()
            for w in s.N[u]:
                if w not in S and (min(u,w),max(u,w)) not in crossed: S.add(w); st.append(w)
        if sum(1 for u in S if u<5)>2: S=set(range(s.m))-S
        l=list(c)
        for u in S: l[u]^=t
        return tuple(l),leg,S
if __name__=="__main__":
    out=subprocess.run(['/home/claude/bin_plantri']+sys.argv[1:],capture_output=True,text=True).stdout
    tab=Counter(); bad=0
    for line in out.splitlines():
        parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
        for v in range(n):
            if len(rot[v])!=5: continue
            d=DD(line,v)
            for c in d.cols:
                L=d.legs(c); x=max(set(L),key=L.count); sing=[i for i in range(5) if L[i]!=x]
                dd=(sing[1]-sing[0])%5; good=dd in (1,4)
                for i in sing:
                    c2,leg,S=d.move(c,i); L2=d.legs(c2); sing2=[k for k in range(5) if L2[k]!=x]; good2=((sing2[1]-sing2[0])%5) in (1,4)
                    delta=(leg-i)%5; delta=delta if delta<=2 else delta-5
                    kind='gg' if (good and good2) else ('bb' if (not good and not good2) else 'gb')
                    sc=L[i]; role=1 if (x,sc,x^sc) in ((1,2,3),(2,3,1),(3,1,2)) else -1
                    dH=(d.H(c2)-d.H(c))%8
                    tab[(kind,delta,role,dH)]+=1
    for k,vv in sorted(tab.items()): print(k,vv)
