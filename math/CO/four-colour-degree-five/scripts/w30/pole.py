import sys
sys.path.insert(0,'/home/claude/w25')
from arcs import D5, sigma, sigma_inv, omega, arcs, side
from lib import canon
line="17 bcdef,afghic,abijd,acjke,adklf,aelmgb,bfmnh,bgnoi,bhopjc,cipkd,djple,ekpqmf,flqng,gmqoh,hnqpi,ioqlkj,lponm"; v=3
d=D5(line,v); typ={c:d.typ(c) for c in d.cols}
print("vertices of D:",d.m,"colourings:",len(d.cols),{t:list(typ.values()).count(t) for t in set(typ.values())})
print("degrees in D:",[len(d.N[u]) for u in range(d.m)])
def comps(c,cols):
    seen=set(); out=[]
    for x in range(d.m):
        if x in seen or c[x] not in cols: continue
        K={x}; st=[x]
        while st:
            y=st.pop()
            for z in d.N[y]:
                if z not in K and c[z] in cols: K.add(z); st.append(z)
        seen|=K; out.append(K)
    return out
# find a pure rotation cycle
seen=set()
for c0 in d.cols:
    if typ[c0]!='C' or c0 in seen: continue
    cyc=[c0]; x=sigma(d,c0)
    while x!=c0 and typ[x]=='C': cyc.append(x); x=sigma(d,x)
    seen|=set(cyc)
    if x!=c0: continue
    print("pure cycle of length",len(cyc))
    for i,c in enumerate(cyc):
        kind,j,sing,x=d.info(c); s,t,u,w=c[j],c[(j+1)%5],c[(j+2)%5],c[(j+3)%5]
        nX=[len([K for K in comps(c,p) if not any(r in K for r in range(5))]) for p in ((s,t),(u,w))]
        nY=[len([K for K in comps(c,p) if not any(r in K for r in range(5))]) for p in ((s,u),(t,w))]
        nZ=[len([K for K in comps(c,p) if not any(r in K for r in range(5))]) for p in ((s,w),(t,u))]
        A=arcs(d,c); P=A['P']
        # pocket of the forward move: side of arc aP containing n_{P+1}
        S=side(d,A['aP'],(P+1)%5)
        o=omega(d,c)
        print("%2d j=%d colours=%s  interior chains st,uw=%s su,tw=%s sw,tu=%s  pocket=%s  omega->%s%s"%(i,j,''.join(map(str,c)),nX,nY,nZ,sorted(S),typ[o],' (same colouring)' if o==c else ''))
    break
