# Nesting test (idea B1): along a run of locked colourings under the rotation T_1 (chain swap), the right pocket Q_i of c_i is the set of
# vertices cut off from the rest by the a-c chain through n_j and n_{j+2} (the side of n_{j+1}). Pockets around the same ring vertex recur
# every 5 steps. How are Q_i and Q_{i+5} related (equal / subset / superset / incomparable)?
import sys, subprocess
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4')
from orbits import D5
from lib import comp, special, canon
from collections import Counter
def locked(N,c):
    j=special(c)
    if j is None: return None
    a=c[j]; n2=(j+2)%5; n3=(j+3)%5
    x1=n2 in comp(N,c,j,a,c[n2]); x2=n3 in comp(N,c,j,a,c[n3])
    return j,x1,x2
def right_pocket(N,c,j):
    a=c[j]; n2=(j+2)%5; L=comp(N,c,j,a,c[n2]); s=(j+1)%5
    Q={s}; st=[s]
    while st:
        x=st.pop()
        for y in N[x]:
            if y not in Q and y not in L: Q.add(y); st.append(y)
    return frozenset(Q)
def T1(N,c,j):
    n1=(j+1)%5; n3=(j+3)%5; b,dd=c[n1],c[n3]; K=comp(N,c,n1,b,dd); l=list(c)
    for x in K: l[x]=b+dd-l[x]
    return tuple(l)
if __name__=="__main__":
    rel=Counter(); sizes=Counter(); shown=0
    for args in sys.argv[1:]:
        out=subprocess.run(['/home/claude/bin_plantri']+args.split(),capture_output=True,text=True).stdout
        for line in out.splitlines():
            parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
            for v in range(n):
                if len(rot[v])!=5: continue
                d=D5(line,v); N=d.N
                for c0 in d.cols:
                    r=locked(N,c0)
                    if r is None or not (r[1] and r[2]): continue
                    # only start at the beginning of a run: predecessor (T_4 image) not locked, or handle cycles by a cap
                    seq=[]; c=c0
                    for step in range(40):
                        r=locked(N,c)
                        if not (r[1] and r[2]): break
                        j=r[0]; seq.append((right_pocket(N,c,j),(j+1)%5)); c=T1(N,c,j)
                    for i in range(len(seq)-5):
                        Qa,ra=seq[i]; Qb,rb=seq[i+5]; assert ra==rb
                        k='equal' if Qa==Qb else 'later smaller' if Qb<Qa else 'later larger' if Qb>Qa else 'incomparable'
                        rel[k]+=1
                        if k=='incomparable' and shown<3: shown+=1; print('example incomparable n=%d v=%d sizes %d %d common %d'%(n,v,len(Qa),len(Qb),len(Qa&Qb)))
                    if len(seq)>=6: sizes[tuple(len(q) for q,_ in seq[:12])]+=1
    print('Q_i versus Q_{i+5}:',dict(rel))
    for k,v in sizes.most_common(8): print('  pocket sizes along a run:',k,'x',v)
