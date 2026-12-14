from lib import *
from collections import Counter
st=Counter()
for n in (10,16,17):
    gs = plantri(n,['-m5']) if n>12 else plantri(n)
    for adj in gs:
        tris=tris_from_rot(adj)
        for v in range(n):
            if len(adj[v])!=5: continue
            D=Disc(tris,v)
            for c in D.colourings():
                cd=D.asdict(c); k,j=D.classify(cd)
                if k!='B': continue
                rc=D.ringcols(cd); a,b,cc,d=rc[j],rc[(j+1)%5],rc[(j+2)%5],rc[(j+3)%5]
                nn=[D.ring[(j+t)%5] for t in range(5)]
                if nn[2] in D.chain(cd,nn[0],{a,cc}):
                    K1=D.chain(cd,nn[1],{b,d}); k1=dict(cd)
                    for w in K1: k1[w]= b if cd[w]==d else d
                    st['kempe_transposition_dS_%d'%abs(D.heawood(k1)-D.heawood(cd))]+=1
                    st['kempe_transposition_d|S|_%d'%abs(abs(D.heawood(k1))-abs(D.heawood(cd)))]+=1
print(sorted(st.items()))
