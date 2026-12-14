# Kempe rotation dynamics on bad colourings at a degree-5 vertex: chains and cycles.
import sys, subprocess
from collections import Counter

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
    cols=[]
    col=[-1]*m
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
                if y not in seen and (c[y]==c1 or c[y]==c2):
                    seen.add(y); st.append(y)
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
    def typ(c):
        j=special(c)
        x1 = ((j+2)%5) in comp(c,j,c[j],c[(j+2)%5])
        x2 = ((j+3)%5) in comp(c,j,c[j],c[(j+3)%5])
        return j,x1,x2
    def phi_plus(c):
        j=special(c); n1=(j+1)%5; n3=(j+3)%5
        b=c[n1]; d=c[n3]
        K=comp(c,n1,b,d)
        assert n3 not in K
        c2=list(c)
        for x in K: c2[x]=b+d-c2[x]
        return canon(c2)
    bad=[c for c in cols if special(c) is not None]
    T={c:typ(c) for c in bad}
    A=sum(1 for c in bad if not T[c][1] and not T[c][2])
    Bx1=[c for c in bad if T[c][1] and not T[c][2]]
    Bx2=[c for c in bad if T[c][2] and not T[c][1]]
    Cs=set(c for c in bad if T[c][1] and T[c][2])
    lens=[]; visited=set()
    for s in Bx1:
        c=phi_plus(s); L=0
        while c in Cs:
            visited.add(c); L+=1; c=phi_plus(c)
        assert T[c][2] and not T[c][1]
        lens.append(L)
    rest=Cs-visited
    cyc=[]
    while rest:
        s=next(iter(rest)); c=s; L=0
        while True:
            rest.discard(c); L+=1; c=phi_plus(c)
            if c==s: break
        cyc.append(L)
    return A,len(Bx1),len(Bx2),len(Cs),lens,cyc

if __name__=='__main__':
    args=sys.argv[1:]
    hist=Counter(); cychist=Counter(); cases=0; mismatch=0
    src=subprocess.run(['/home/claude/bin_plantri']+args,capture_output=True,text=True).stdout
    for line in src.splitlines():
        if not line.strip(): continue
        n,rot=parse(line)
        for v in range(n):
            if len(rot[v])!=5: continue
            A,b1,b2,C,lens,cyc=analyse(n,rot,v); cases+=1
            if b1!=b2: mismatch+=1
            for L in lens: hist[L]+=1
            for L in cyc: cychist[L]+=1
            if cyc and cychist.total()<=8: print('cycle',cyc,'A,B,C=',A,b1+b2,C,line.strip(),chr(97+v))
            if lens and max(lens)>3 and hist[max(lens)]<=3: print('long chain',sorted(lens),line.strip(),chr(97+v))
    print('args',args,'cases',cases,'Bx1!=Bx2:',mismatch)
    print('chain length histogram (number of C per chain):',sorted(hist.items()))
    print('cycle length histogram (classes):',sorted(cychist.items()))
