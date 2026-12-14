# Look at sigma-orbits with a given type pattern and print, for each colouring, class, level, type and the image under omega (orbit id, position, type).
import sys
from arcs import *
from collections import Counter
code={'A':'a','B':'b','C':'c','G0':'0','G1':'1','G2':'2'}
def look(line,v,want,limit):
    d=D5(line,v); seen={}; orbs=[]
    for c0 in d.cols:
        if c0 in seen: continue
        orb=[]; c=c0
        while c not in seen: seen[c]=(len(orbs),len(orb)); orb.append(c); c=sigma(d,c)
        orbs.append(orb)
    out=0
    for oi,orb in enumerate(orbs):
        s=''.join(code[d.typ(c)] for c in orb)
        rots=[s[i:]+s[:i] for i in range(len(s))]
        if want not in rots: continue
        i0=rots.index(want); orb=orb[i0:]+orb[:i0]; s=want
        print(line,'v=%d'%v,'orbit',oi,s)
        h=0
        for k,c in enumerate(orb):
            kind,j,sing,x=d.info(c); w=omega(d,c); oj,pj=seen[w]
            A=arcs(d,c); sh=len(set(A['aP'])&set(A['aQ']))
            wt=code[d.typ(w)]
            print('   %2d %s class %s%d level %2d  common edges %d   omega -> orbit %d (%s) type %s%s'%(k,s[k],kind,j,h,sh,oj,''.join(code[d.typ(cc)] for cc in orbs[oj]) if len(orbs[oj])<=24 else 'len%d'%len(orbs[oj]),wt,'  (fixed)' if w==c else ''))
            nx=orb[(k+1)%len(orb)]; kn=d.info(nx)[0]
            h+= (1 if kind!=kn else (-1 if kind=='B' else 3))
        out+=1
        if out>=limit: break
    return out
if __name__=="__main__":
    want=sys.argv[1]; limit=int(sys.argv[2]); n=0
    for ln in sys.stdin:
        ln=ln.strip()
        if not ln: continue
        rot=ln.split()[1].split(',')
        for v in range(len(rot)):
            if len(rot[v])==5:
                n+=look(ln,v,want,limit-n)
                if n>=limit: sys.exit()
