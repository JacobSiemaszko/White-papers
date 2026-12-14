# Per rho-fibre statistics: fix special vertex and the partition {a,b}|{c,d} (a = special colour, b = its ring neighbours' colour).
# A fibre = all colourings with the same ring colouring and the same rho partition (free rho-clusters flipped arbitrarily).
import sys, subprocess
from collections import Counter, defaultdict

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
    def typ(c):
        j=special(c); n0,n1,n2,n3,n4=[(j+t)%5 for t in range(5)]
        a,b,cc,d=c[n0],c[n1],c[n2],c[n3]
        x1=n2 in comp(c,n0,a,cc); x2=n3 in comp(c,n0,a,d)
        if not x1 and not x2: return 'A'
        if x1!=x2: return 'B'
        K1=comp(c,n1,b,d); K4=comp(c,n4,b,cc)
        if not touch(K1,K4): return 'Ck'
        c1=flip(c,K1,b,d); j1=n4 in comp(c1,n2,cc,b)
        c4=flip(c,K4,b,cc); j4=n1 in comp(c4,n3,d,b)
        return 'Cd' if (j1 and j4) else ('Cs' if (j1 or j4) else 'Ci')
    fib=defaultdict(Counter)
    for c in cols:
        j=special(c)
        if j is None: continue
        a,b=c[j],c[(j+1)%5]
        key=(j,tuple(1 if x in (a,b) else 0 for x in c))
        fib[key][typ(c)]+=1
    return fib

if __name__=='__main__':
    args=sys.argv[1:]
    out=subprocess.run(['/home/claude/bin_plantri']+args,capture_output=True,text=True).stdout
    nf=0; v1=v2=v3=v4=0; withd=0; sizes=Counter(); ex=[]
    for line in out.splitlines():
        if not line.strip(): continue
        n,rot=parse(line)
        for v in range(n):
            if len(rot[v])!=5: continue
            for key,cnt in analyse(n,rot,v).items():
                nf+=1; A=cnt['A'];B=cnt['B'];Ck=cnt['Ck'];Ci=cnt['Ci'];Cs=cnt['Cs'];Cd=cnt['Cd']; tot=sum(cnt.values())
                if Cd>0:
                    withd+=1; sizes[tot]+=1
                    if Cd>A+Ck: v1+=1
                    if 2*Cd>2*A+2*Ck+B: v2+=1
                    if 2*Cd>tot:
                        v3+=1
                        if len(ex)<4: ex.append((dict(cnt),line.strip(),chr(97+v)))
                    if Cd==tot: v4+=1
    print('args',args,'fibres',nf,'with deep-locked',withd)
    print('  per-fibre violations: Cd<=A+Ck:',v1,'  2Cd<=2A+2Ck+B:',v2,'  Cd<=half of fibre:',v3,'  fibre entirely deep-locked:',v4)
    print('  sizes of fibres containing deep-locked colourings:',sorted(sizes.items())[:12])
    for e in ex: print('   example',e)
