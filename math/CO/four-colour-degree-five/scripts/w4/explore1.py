# Canonical involutions iota_{pq} (flip ALL interior {p,q}-clusters) on colourings with a fixed bad ring colouring.
# Question: do deeply locked colourings (Cd) always leave Cd under some canonical move? orbit statistics.
import sys
from collections import Counter
from lib import *
def analyse(m,N,stats,label,show):
    D=Disc(m,N); cols=colourings(m,N)
    bad=[c for c in cols if special(c) is not None]
    deep=[c for c in bad if D.typ(c)=='Cd']
    if not deep: return
    stats['cases']+=1; stats['deep']+=len(deep)
    seenorb=set()
    for c in deep:
        j=special(c); r=[c[(j+t)%5] for t in range(5)]
        a,b,cc,d=r[0],r[1],r[2],r[3]
        pairs={'ab':(a,b),'cd':(cc,d),'ac':(a,cc),'bd':(b,d),'ad':(a,d),'bc':(b,cc)}
        mi={k:sum(1 for K,t in D.clusters(c,*pq) if not t) for k,pq in pairs.items()}
        rig=(mi['ab']+mi['cd']==0, mi['ac']+mi['bd']==0, mi['ad']+mi['bc']==0)
        stats['rigid'+''.join(str(int(x)) for x in rig)]+=1
        res={k:D.typ(D.iota(c,*pq)) for k,pq in pairs.items()}
        for k,v in res.items(): stats[(k,v)]+=1
        esc=[k for k,v in res.items() if v!='Cd']
        stats['escapes_by_single_iota' if esc else 'no_single_iota_escape']+=1
        # orbit under the 6 iotas
        if c in seenorb: continue
        orb={c}; st=[c]
        while st:
            x=st.pop()
            jx=special(x); rx=[x[(jx+t)%5] for t in range(5)]
            px=[(rx[0],rx[1]),(rx[2],rx[3]),(rx[0],rx[2]),(rx[1],rx[3]),(rx[0],rx[3]),(rx[1],rx[2])]
            for pq in px:
                y=D.iota(x,*pq)
                if y not in orb: orb.add(y); st.append(y)
        seenorb|=orb
        tc=Counter(D.typ(x) for x in orb)
        stats['orbits']+=1
        if len(tc)==1:
            stats['orbits_all_deep']+=1; stats['orbit_all_deep_size_%d'%len(orb)]+=1
            if show[0]<4: show[0]+=1; print('  all-deep Gamma-orbit, size',len(orb),label)
        fr=tc['Cd']/len(orb)
        stats['maxfrac']=max(stats.get('maxfrac',0),fr if len(tc)>1 else 0)
if __name__=='__main__':
    stats=Counter(); show=[0]
    if sys.argv[1]=='errera':
        import networkx as nx
        G=nx.Graph(); Nn,S=0,16
        R1=[1,2,3,4,5]; R2=[6,7,8,9,10]; R3=[11,12,13,14,15]
        for i in range(5):
            G.add_edge(Nn,R1[i]); G.add_edge(S,R3[i])
            G.add_edge(R1[i],R1[(i+1)%5]); G.add_edge(R2[i],R2[(i+1)%5]); G.add_edge(R3[i],R3[(i+1)%5])
            G.add_edge(R1[i],R2[i]); G.add_edge(R1[i],R2[(i+1)%5])
            G.add_edge(R2[i],R3[i]); G.add_edge(R2[i],R3[(i+1)%5])
        ok,emb=nx.check_planarity(G)
        rot=[list(emb.neighbors_cw_order(v)) for v in range(17)]
        for v in (0,1,6):
            if len(rot[v])!=5: continue
            m,N,keep=disc(17,rot,v); analyse(m,N,stats,'errera v=%d'%v,show)
    else:
        for line,(n,rot) in graphs(sys.argv[1:]):
            for v in range(n):
                if len(rot[v])!=5: continue
                m,N,keep=disc(n,rot,v); analyse(m,N,stats,line+' '+chr(97+v),show)
    for k in sorted(stats,key=str): print(k,stats[k])
