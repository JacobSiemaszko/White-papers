from lib import *
from collections import defaultdict
# explicit example: total crossings of x-y and x-z curve systems not determined by ring data
done=False
for n in (10,):
    for gi,adj in enumerate(plantri(n)):
        tris=tris_from_rot(adj)
        for v in range(n):
            if len(adj[v])!=5: continue
            D=Disc(tris,v)
            groups=defaultdict(list)
            for c in D.colourings():
                cd=D.asdict(c); x,parts,vals=D.particles(cd)
                nc=0
                for e,tl in D.etri.items():
                    if len(tl)==2 and D.val(cd,e)==x:
                        opp=[w for ti in tl for w in D.tris[ti] if w not in e]
                        if cd[opp[0]]!=cd[opp[1]]: nc+=1
                key=(D.classify(cd),tuple(D.ringcols(cd)),tuple(trisign(*[cd[w] for w in D.tris[D.etri[e][0]]]) for e in D.ringedge), tuple(cd[[w for w in D.tris[D.etri[e][0]] if w not in e][0]] for e in D.ringedge))
                groups[key].append((nc,cd))
            for key,l in groups.items():
                if len({a for a,b in l})>1 and not done:
                    done=True
                    print('n',n,'graph',gi,'adj',adj,'v',v,'ring',D.ring)
                    print('class',key[0],'ring colours',key[1],'ring-triangle signs',key[2],'apex colours',key[3])
                    for a,b in l: print('  crossings',a,'colouring',b)
