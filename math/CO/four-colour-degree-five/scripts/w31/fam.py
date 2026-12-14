# Families (2-colourings) along the locked cycle and along its partner orbit in a tower; compare rotation families with jump families.
import sys
sys.path.insert(0,'/home/claude/w25')
from arcs import D5, sigma, sigma_inv, omega
k=int(sys.argv[1]) if len(sys.argv)>1 else 3; n=5*k+2
line=[l.strip() for l in open('/home/claude/w13/towers.txt') if l.strip() and int(l.split()[0])==n][0]
d=D5(line,0,base=48); typ={c:d.typ(c) for c in d.cols}; m=d.m
rot0=[ord(ch)-48 for ch in line.split()[1].split(',')[0]]
keep=rot0+[u for u in range(n) if u!=0 and u not in rot0]; idx={u:i for i,u in enumerate(keep)}
name={}
for r in range(k):
    for i in range(5): name[idx[1+5*r+i]]="%d.%d"%(r,i)
name[idx[1+5*k]]="S"
def fams(c):
    out=[]
    for a in (1,2,3):
        f=tuple(((c[v]&a)!=0)^((c[v]&a)==a and a==3) if False else (bin(c[v]&a).count('1')&1) for v in range(m))
        f=tuple(x^f[0] for x in f); out.append(f)
    return out
def mono(f): return [i for i in range(5) if f[i]==f[(i+1)%5]]
def onemono(c): return [f for f in fams(c) if len(mono(f))==1]
def kept(c,c2):
    A=onemono(c); B=onemono(c2); s=[f for f in A if f in B]; assert len(s)==1; return s[0]
def diff(f,g):
    D=[v for v in range(m) if f[v]!=g[v]]
    if len(D)>m//2: D=[v for v in range(m) if f[v]==g[v]]
    return sorted(name[v] for v in D)
c0=next(c for c in d.cols if typ[c]=='C' and all(typ[y]=='C' for y in (sigma(d,c),sigma_inv(d,c))) and typ[omega(d,c)]=='C')
cyc=[c0]; x=sigma(d,c0)
while x!=c0: cyc.append(x); x=sigma(d,x)
F=[kept(cyc[i],cyc[(i+1)%len(cyc)]) for i in range(len(cyc))]     # F[i] = family of the step c_i -> c_{i+1}
print("locked cycle: family F_i of the step c_i -> c_{i+1}: mono edge, and F_{i+1} xor F_{i-1} (= pocket of step i):")
for i in range(1,5): print("   i=%d mono edge at D5 leg %s   pocket %s"%(i,mono(F[i]),diff(F[(i+1)%20],F[i-1])))
a=omega(d,cyc[1]); orb=[a]; x=sigma(d,a)
for _ in range(8): orb.append(x); x=sigma(d,x)
A=[kept(orb[i],orb[i+1]) for i in range(8)]                         # A[i] = family of the step orb_i -> orb_{i+1}
print("partner orbit from a=omega(c_1): types",[typ[y] for y in orb])
for i in range(8): print("   step %d (%s->%s): family mono edge %s"%(i,typ[orb[i]],typ[orb[i+1]],mono(A[i])))
print("differences between rotation families F_i and partner families A_i (smaller side listed):")
for i in range(0,5):
    for jx in range(0,6):
        D=diff(F[i],A[jx])
        if len(D)<=6: print("   F_%d vs A_%d: %s"%(i,jx,D))
# omega data: side T of gamma for c_1, c_2, c_3
for i in (1,2,3):
    c=cyc[i]; o=omega(d,c)
    fc=fams(c); fo=fams(o)
    print("c_%d: families of c and omega(c) agree in %d of 3; differing sides:"%(i,sum(f in fo for f in fc)),[diff(f,g) for f in fc for g in fo if f!=g and len(diff(f,g))<=7])
