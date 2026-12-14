# All pure rotation cycles in the listed cases: winding numbers, check of  sum_x (2-deg x) w(x) = sum_i xi(c_i),  w(x) = (B_x - W_x)/4,  ring never overtaken.
import sys
sys.path.insert(0,'/home/claude/w25')
from arcs import D5, sigma, sigma_inv, omega, arcs, side
def lmove(d,c,i):
    L=d.legs(c); x=max(set(L),key=L.count); t=x^L[i]
    crossed,leg=d.arc(c,i); S=side(d,crossed,i)
    l=list(c)
    for u in S: l[u]^=t
    return tuple(l),S
def comps(d,c,cols):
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
def xi(d,c):
    kind,j,sing,x=d.info(c); s,t,u,w=c[j],c[(j+1)%5],c[(j+2)%5],c[(j+3)%5]
    a=sum(1 for K in comps(d,c,(s,t)) if not any(r in K for r in range(5)))
    b=sum(1 for K in comps(d,c,(u,w)) if not any(r in K for r in range(5)))
    return a-b,a,b
tot=0
for fn in sys.argv[1:]:
    lines=[l.strip() for l in open(fn)]
    for k in range(0,len(lines),2):
        line=lines[k]; v=int(lines[k+1].split()[1].split('=')[1])
        d=D5(line,v); m=d.m; typ={c:d.typ(c) for c in d.cols}; seen=set()
        for c0 in d.cols:
            if c0 in seen or typ[c0]!='C': continue
            o=[c0]; x=sigma(d,c0)
            while x!=c0: o.append(x); x=sigma(d,x)
            seen|=set(o)
            if any(typ[y]!='C' for y in o): continue
            kind,j,sing,xx=d.info(c0); s,t,u,w=c0[j],c0[(j+1)%5],c0[(j+2)%5],c0[(j+3)%5]; pos={t:0,w:1,s:2,u:3}
            c=c0; totw=[0]*m; BW=[0]*m; steps=0; sxi=0; xis=[]; overt_ring=0; nrig=0
            while True:
                kind,j,sing,xx=d.info(c); mu=c[j]
                for y in range(m): BW[y]+= 1 if (pos[c[y]]-pos[mu])%2==0 else -1
                e,a,b=xi(d,c); sxi+=e; xis.append((a,b)); nrig+= (a==0 and b==0)
                c2,S=lmove(d,c,(j+1)%5)
                assert sum(1 for r in range(5) if r in S)==1
                for y in S:
                    dl=(pos[c2[y]]-pos[c[y]])%4; totw[y]+= 1 if dl==1 else -1
                c=c2; steps+=1
                if c==c0: break
            wv=[x//4 for x in totw]
            assert all(4*wv[y]==BW[y] for y in range(m)), "w = (B-W)/4 fails"
            gb=sum((2-len(d.N[y]))*wv[y] for y in range(m)); assert gb==sxi, ("Gauss-Bonnet fails",gb,sxi)
            if wv[:5]!=[1]*5: print('   NOTE: ring windings',wv[:5],'unlabelled length',len(o),'labelled period',steps)
            assert len(set(wv[:5]))==1 and wv[0]*20==steps
            # deficit at ring vertices
            defs=[sum(wv[r]-wv[y] for y in d.N[r] if y>=5) for r in range(5)]
            assert all(wv[y]<=wv[r] for r in range(5) for y in d.N[r] if y>=5)
            for r in range(5):
                inner=[y for y in d.N[r] if y>=5]
                if len(d.N[r])==4: assert len(inner)==2 and wv[inner[0]]+wv[inner[1]]==2*wv[r]-steps//5, 'degree-5 ring vertex: inner windings do not sum to -2'
            deg5=sum(1 for r in range(5) if len(d.N[r])==4)
            tot+=1
            print("%s v=%d len %d period %d: w inside %s  sum_xi=%d  (st,uw) chains %s  X-rigid steps %d  ring deficits %s"%(line.split()[0],v,len(o),steps,sorted(wv[5:]),sxi,''.join("%d%d "%ab for ab in xis),nrig,defs))
print("pure cycles:",tot,"; all identities hold (ring winds once, never overtaken, w=(B-W)/4, degree-weighted identity, degree-5 ring vertices: inner windings add up to -2)")
