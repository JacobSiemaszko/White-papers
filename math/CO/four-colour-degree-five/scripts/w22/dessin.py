# The two bijections sigma (forward particle move) and omega (recolour the arc gamma joining the particles) on the colourings of D up to colour permutation.
# Each orbit Omega of <sigma, omega> with the triple (sigma^2, sigma^-1 omega, omega sigma^-1) is a constellation; its Euler characteristic:
#   chi = cyc(sigma^2) + cyc(omega sigma) + cyc(omega sigma^-1) - |Omega|        (on Omega)
# Prints, per case, the orbits with (size, good, bad, chi, numbers of cycles) and tallies the genus.
import sys
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4'); sys.path.insert(0,'/home/claude/w23')
from orbits import D5
from lib import canon
from gclass import UF
from collections import Counter, defaultdict
def chain(d,c,a,p,q):
    K={a}; st=[a]
    while st:
        x=st.pop()
        for y in d.N[x]:
            if y not in K and c[y] in (p,q): K.add(y); st.append(y)
    return K
def omega(d,c):
    kind,j,sing,x=d.info(c)
    a=j; b=(j+2)%5 if kind=='B' else (j+1)%5
    K=chain(d,c,a,c[a],c[a]^x); K2=chain(d,c,b,c[b],c[b]^x)
    S={a}; st=[a]
    while st:
        u=st.pop()
        for w in d.N[u]:
            if w in S: continue
            if (u in K and w in K2) or (u in K2 and w in K): continue
            S.add(w); st.append(w)
    assert b not in S
    l=list(c)
    for u in S: l[u]^=x
    return canon(tuple(l))
def cycles(perm,pts):
    seen=set(); out=[]
    for s in pts:
        if s in seen: continue
        L=0; c=s
        while c not in seen: seen.add(c); c=perm[c]; L+=1
        out.append(L)
    return out
def analyse(line,v,tot,verbose):
    d=D5(line,v); idx=d.index; n=len(d.cols); sig=[0]*n; om=[0]*n; good=[False]*n
    for ci,c in enumerate(d.cols):
        kind,j,sing,x=d.info(c); act=(j+1)%5 if kind=='B' else j
        sig[ci]=idx[d.move(c,act)[0]]; om[ci]=idx[omega(d,c)]; good[ci]=(kind=='P')
    assert sorted(sig)==list(range(n)) and all(om[om[i]]==i for i in range(n))
    inv=[0]*n
    for i in range(n): inv[sig[i]]=i
    U=UF(n)
    for i in range(n): U.u(i,sig[i]); U.u(i,om[i])
    comp=defaultdict(list)
    for i in range(n): comp[U.f(i)].append(i)
    s2=[sig[sig[i]] for i in range(n)]; os_=[om[sig[i]] for i in range(n)]; osi=[om[inv[i]] for i in range(n)]
    for pts in comp.values():
        g=sum(good[i] for i in pts); b=len(pts)-g
        c1=cycles(s2,pts); c2=cycles(os_,pts); c3=cycles(osi,pts); chi=len(c1)+len(c2)+len(c3)-len(pts)
        # connectivity of the orientation-preserving subgroup <sigma^2, omega sigma>
        U2=UF(n)
        for i in pts: U2.u(i,s2[i]); U2.u(i,os_[i])
        ncomp=len({U2.f(i) for i in pts})
        tot['orbits']+=1; tot['chi=%d comps=%d'%(chi,ncomp)]+=1
        if verbose: print('  size %4d good %3d bad %3d  chi %3d comps %d  cyc(s2)=%d cyc(os)=%d cyc(os^-1)=%d  os lengths %s'%(len(pts),g,b,chi,ncomp,len(c1),len(c2),len(c3),dict(Counter(c2))))
if __name__=="__main__":
    tot=Counter(); verbose=len(sys.argv)>1
    for ln in sys.stdin:
        ln=ln.strip()
        if not ln: continue
        rot=ln.split()[1].split(',')
        for v in range(len(rot)):
            if len(rot[v])==5:
                if verbose: print(ln,v)
                analyse(ln,v,tot,verbose)
    for k,v in sorted(tot.items()): print(k,v)
