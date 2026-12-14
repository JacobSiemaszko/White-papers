import sys
from lib import *
line=sys.argv[1]; vch=sys.argv[2]
n,rot=parse(line); v=ord(vch)-97
m,N,keep=disc(n,rot,v); D=Disc(m,N); cols=colourings(m,N)
print('disc vertices (index: original letter, nbrs):')
for i in range(m): print('  %d:%s%s nbrs %s'%(i,chr(97+keep[i]),' (ring)' if i<5 else '',N[i]))
from collections import Counter
print('type counts',sorted(Counter(D.typ(c) for c in cols).items()))
L='abcd'
for c in cols:
    if D.typ(c)!='Cd': continue
    j=special(c); r=[c[(j+t)%5] for t in range(5)]
    nm={r[0]:'a',r[1]:'b',r[2]:'c',r[3]:'d'}
    s=''.join(nm[x] for x in c)
    print('deep-locked, special j=%d: colours(ring|interior) %s | %s'%(j,s[:5],s[5:]))
    for k,pq in (('ab',(r[0],r[1])),('cd',(r[2],r[3])),('ac',(r[0],r[2])),('bd',(r[1],r[3])),('ad',(r[0],r[3])),('bc',(r[1],r[2]))):
        cl=[sorted(K) for K,t in D.clusters(c,*pq) if not t]
        c2=D.iota(c,*pq)
        print('    %s interior clusters %s -> iota gives %s : %s'%(k,cl,''.join(nm[x] for x in c2)[5:],D.typ(c2)))
