# Print a rho-rigid colouring as a diagram: spine vertices u_1..u_N, each with a stub up (side of ring vertices n2,n3) or down
# (side of n4,n0,n1), chords as matching, legs. Also the lollipop partners.
import sys
from lolli import *
def side_info(Du,c,path,ls,le,j):
    # each face on the path has 2 cut edges (path edges) and 1 uncut edge (chord or leg). side = which class the uncut edge lies in.
    r=[c[(j+u)%5] for u in range(5)]; X=(r[0],r[1])
    out=[]
    for i,f in enumerate(path):
        tri=Du.faces[f]
        unc=[(a,b) for a,b in ((tri[0],tri[1]),(tri[0],tri[2]),(tri[1],tri[2])) if (c[a] in X)==(c[b] in X)][0]
        down=c[unc[0]] in X         # uncut edge inside the a-b tree (side of n4,n0,n1)
        fs=Du.edge[unc]
        if len(fs)==1:
            t=unc[0] if (unc[0]+1)%5==unc[1] else unc[1]
            partner='leg%d'%((t-j)%5)            # relative leg index: leg k = ring edge (n_{j+k},n_{j+k+1})
        else:
            g=fs[0] if fs[1]==f else fs[1]; partner=path.index(g)+1
        out.append(('D' if down else 'U',partner))
    return out
def show(line,vch,want=('Cd',),tronly=False,limit=3):
    n,rot=parse(line); v=ord(vch)-97
    Du=Dual(n,rot,v); D=Disc(Du.m,Du.N); cols=colourings(Du.m,Du.N); k=0
    for c in cols:
        j=special(c)
        if j is None or D.typ(c) not in want: continue
        r=[c[(j+u)%5] for u in range(5)]
        sp=Du.path_of(c,r[0],r[1])
        if sp is None: continue
        path,ls,le=sp
        if (ls-j)%5!=1: path,ls,le=path[::-1],le,ls
        info=side_info(Du,c,path,ls,le,j)
        print('type',D.typ(c),'special',j,'N =',len(path),' spine from leg1 to leg3:')
        print('   sides  : '+' '.join(s for s,p in info))
        print('   partner: '+' '.join(str(p) for s,p in info))
        for st,en,pp in ((ls,le,path),(le,ls,path[::-1])):
            p2,e2,steps=Du.lollipop(pp,st,en); c2=Du.colouring_of(p2,st,e2)
            print('   keep leg%d: partner ends at leg%d after %d rotations, type %s'%((st-j)%5,(e2-j)%5,steps,D.typ(c2)))
        k+=1
        if k>=limit: break
if __name__=='__main__':
    show(sys.argv[1],sys.argv[2])
