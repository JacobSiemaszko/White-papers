# Poles of the Errera-type towers (N, k rings of five, S): orbits of the particle moves at the pole N, pure rotation cycles, runs, omega.
import sys
sys.path.insert(0,'/home/claude/w25')
from arcs import D5, sigma, sigma_inv, omega
from collections import Counter
lines=[l.strip() for l in open('/home/claude/w13/towers.txt') if l.strip()]
for line in lines:
    n=int(line.split()[0]); k=(n-2)//5
    if k<3 or k>6: continue
    d=D5(line,0,base=48); typ={c:d.typ(c) for c in d.cols}
    cnt=Counter(typ.values()); good=cnt['G0']+cnt['G1']+cnt['G2']; bad=cnt['A']+cnt['B']+cnt['C']
    seen=set(); orbs=Counter(); neg=[]; runs=Counter()
    for c in d.cols:
        if c in seen: continue
        o=[c]; x=sigma(d,c)
        while x!=c: o.append(x); x=sigma(d,x)
        seen|=set(o)
        g=sum(typ[y].startswith('G') for y in o); b=len(o)-g; Q5=3*g-b
        word=''.join({'G0':'0','G1':'1','G2':'2','A':'a','B':'b','C':'c'}[typ[y]] for y in o)
        # canonical rotation of the word
        w=min(word[i:]+word[:i] for i in range(len(word)))
        orbs[(len(o),g,b)]+=1
        if Q5<0: neg.append((len(o),g,b,w if len(w)<80 else w[:80]+'...'))
        # locked runs
        if 'c' in word:
            if set(word)=={'c'}: runs['pure cycle of %d'%len(word)]+=1
            else:
                i0=next(i for i,ch in enumerate(word) if ch!='c'); ww=word[i0:]+word[:i0]; r=0
                for ch in ww+'x':
                    if ch=='c': r+=1
                    else:
                        if r: runs[r]+=1
                        r=0
    lockd=[c for c in d.cols if typ[c]=='C']; omt=Counter(typ[omega(d,c)] for c in lockd)
    print("k=%d n=%d colourings=%d good=%d bad=%d ratio=%.4f  types=%s"%(k,n,len(d.cols),good,bad,bad/good,dict(cnt)))
    print("   orbits (length, good, bad): count ->",sorted(orbs.items())[:12],"..." if len(orbs)>12 else "")
    print("   negative orbits:",neg[:6])
    print("   locked runs (length: count):",sorted(runs.items(),key=lambda z:str(z[0])))
    print("   omega-images of locked colourings:",dict(omt))
