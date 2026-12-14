# Towers: for every sigma-orbit with negative winding at the pole: pattern word, and the types of the omega-images along the orbit (same order).
import sys, time
sys.path.insert(0,'/home/claude/w25')
from arcs import D5, sigma, sigma_inv, omega
from collections import Counter
k=int(sys.argv[1]); n=5*k+2
line=[l.strip() for l in open('/home/claude/w13/towers.txt') if l.strip() and int(l.split()[0])==n][0]
t0=time.time(); d=D5(line,0,base=48); typ={c:d.typ(c) for c in d.cols}
L={'G0':'0','G1':'1','G2':'2','A':'a','B':'b','C':'c'}
cnt=Counter(typ.values()); good=cnt['G0']+cnt['G1']+cnt['G2']; bad=len(d.cols)-good
print("k=%d n=%d colourings=%d good=%d bad=%d ratio=%.5f (%.0fs)"%(k,n,len(d.cols),good,bad,bad/good,time.time()-t0))
seen=set(); orbs=[]
for c in d.cols:
    if c in seen: continue
    o=[c]; x=sigma(d,c)
    while x!=c: o.append(x); x=sigma(d,x)
    seen|=set(o); orbs.append(o)
orbit_of={}
for i,o in enumerate(orbs):
    for c in o: orbit_of[c]=i
Q=[ (3*sum(typ[y][0]=='G' for y in o)-len(o))//5 + 0 for o in orbs]   # note 3g - b = 4g - len
Q=[(4*sum(typ[y][0]=='G' for y in o)-len(o))/5 for o in orbs]
print("orbits:",len(orbs)," windings:",sorted(Counter(Q).items()))
runs=Counter()
for i,o in enumerate(orbs):
    word=''.join(L[typ[y]] for y in o)
    if 'c' in word and set(word)!={'c'}:
        i0=next(j for j,ch in enumerate(word) if ch!='c'); ww=word[i0:]+word[:i0]; r=0
        for ch in ww+'x':
            if ch=='c': r+=1
            else:
                if r: runs[r]+=1
                r=0
    if Q[i]<0:
        om=''.join(L[typ[omega(d,y)]] for y in o)
        nb=Counter(orbit_of[omega(d,y)] for y in o); 
        print("  NEGATIVE orbit len=%d Q=%g word(period)=%s"%(len(o),Q[i],word[:len(word)//10] if len(word)%10==0 and word==word[:len(word)//10]*10 else word[:60]))
        print("      omega-images:       %s"%(om[:len(om)//10] if len(om)%10==0 and om==om[:len(om)//10]*10 else om[:60]))
        print("      neighbour orbits under omega: ",sorted(((len(orbs[j]),Q[j],m) for j,m in nb.items()),key=lambda z:-z[2])[:6]," sum of Q over distinct neighbours = %g"%sum(Q[j] for j in nb))
print("locked runs:",sorted(runs.items()))
