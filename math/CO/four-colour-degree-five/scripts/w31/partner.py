# Three-ring tower: the locked 20-cycle c_0..c_19 and its partner orbit under omega.  Print c_1, c_2, c_3 and the stretch a=omega(c_1) -> ... -> a'=omega(c_3) of the partner.
import sys
sys.path.insert(0,'/home/claude/w25')
from arcs import D5, sigma, sigma_inv, omega
k=int(sys.argv[1]) if len(sys.argv)>1 else 3; n=5*k+2
line=[l.strip() for l in open('/home/claude/w13/towers.txt') if l.strip() and int(l.split()[0])==n][0]
d=D5(line,0,base=48); typ={c:d.typ(c) for c in d.cols}
rot0=[ord(ch)-48 for ch in line.split()[1].split(',')[0]]
keep=rot0+[u for u in range(n) if u!=0 and u not in rot0]; idx={u:i for i,u in enumerate(keep)}
def show(c): return ' '.join(''.join(str(c[idx[1+5*r+i]]) for i in range(5)) for r in range(k))+' S'+str(c[idx[1+5*k]])
def cls(c):
    kind,j,sing,x=d.info(c); return "%s%d(R0[%d])"%(kind,j,(-j)%5)
c0=next(c for c in d.cols if typ[c]=='C' and all(typ[y]=='C' for y in (sigma(d,c),sigma_inv(d,c))) and typ[omega(d,c)]=='C')
cyc=[c0]; x=sigma(d,c0)
while x!=c0: cyc.append(x); x=sigma(d,x)
print("locked cycle, length",len(cyc))
for i in range(0,6): print("  c_%d %-12s %s   omega -> %s %-12s %s"%(i,cls(cyc[i]),show(cyc[i]),typ[omega(d,cyc[i])],cls(omega(d,cyc[i])),show(omega(d,cyc[i]))))
a=omega(d,cyc[1]); print("partner orbit from a = omega(c_1):")
x=a
for step in range(9):
    tag=''
    for i,c in enumerate(cyc):
        if omega(d,c)==x: tag=' = omega(c_%d)'%i
    print("  %-3s %-12s %s%s"%(typ[x],cls(x),show(x),tag)); x=sigma(d,x)
print("and backwards from a:")
x=a
for step in range(5):
    x=sigma_inv(d,x); tag=''
    for i,c in enumerate(cyc):
        if omega(d,c)==x: tag=' = omega(c_%d)'%i
    print("  %-3s %-12s %s%s"%(typ[x],cls(x),show(x),tag))
