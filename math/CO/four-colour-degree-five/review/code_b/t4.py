import sys, itertools
from lib import *
from collections import Counter
PAIRS = [frozenset(p) for p in itertools.combinations(range(4), 2)]
def cyc(perm):
    seen=set(); n=0
    for i in range(len(perm)):
        if i in seen: continue
        n+=1
        while i not in seen: seen.add(i); i=perm[i]
    return n
def perms(D):
    cols = D.colourings(); idx = {c:i for i,c in enumerate(cols)}
    cds=[D.asdict(c) for c in cols]
    def fwd(cd):
        k,u = D.classify(cd); return (u+1)%5 if k=='B' else u
    sig=[idx[D.canon(D.move(cd,fwd(cd)))] for cd in cds]
    om=[idx[D.canon(D.omega(cd))] for cd in cds]
    return cols,cds,sig,om
# icosahedron
adj = plantri(12,['-m5'])[0]
D = Disc(tris_from_rot(adj),0)
cols,cds,sig,om = perms(D)
N=len(cols)
so=[sig[om[i]] for i in range(N)]
print('icosa N',N,'cycles sigma',cyc(sig),'omega',cyc(om),'fixed pts of omega',sum(om[i]==i for i in range(N)),'sigma*omega',cyc(so))
chi = cyc(sig)+cyc(om)+cyc(so)-N
print('dessin chi',chi,'genus',(2-chi)/2)
# three-involution version on colourings mod V4? use labelled lifts: skip
# gears on the tower pole
D = Disc(tower(3),0)
cols,cds,sig,om = perms(D)
start=None
for cd in cds:
    k,u=D.classify(cd)
    if k!='B': continue
    c=cd; ok=True
    for s in range(20):
        kk,uu=D.classify(c)
        if kk!='B': ok=False;break
        c=D.move(c,(uu+1)%5)
        if D.classify(c)[0]!='B': ok=False;break
    if ok: start=cd;break
c=dict(start)
steps=[]
pos={u:0 for u in D.verts}
BW={u:0 for u in D.verts}
sumxi=0; sumeta=0
first=dict(c)
def nint(cd,pair):
    rs=set(D.ring)
    return sum(1 for ch in D.chains(cd,pair) if not (ch&rs))
for s in range(20):
    k,j=D.classify(c); rc=D.ringcols(c)
    a,b,cc,d=rc[j],rc[(j+1)%5],rc[(j+2)%5],rc[(j+3)%5]
    new,end,cr,tr,reg=D.move(c,(j+1)%5,info=True)
    xi=nint(c,frozenset((a,b)))-nint(c,frozenset((cc,d)))
    eta=nint(c,frozenset((a,cc)))-nint(c,frozenset((b,d)))
    sumxi+=xi; sumeta+=eta
    for u in D.verts:
        inspecial = c[u] in (a,b)
        BW[u]+= 1 if inspecial else -1
        if u in reg:
            pos[u]+= 1 if inspecial else -1
    c=new
print('returned exactly:',c==first)
print('ring windings',[pos[u]/4 for u in D.ring])
print('second ring windings',[pos[u]/4 for u in range(6,11)], 'third', [pos[u]/4 for u in range(11,16)], 'pole', pos[16]/4)
print('(v) all-step count equals 4w:', all(BW[u]==pos[u] for u in D.verts))
print('(vi) lhs', sum((2-D.deg[u])*pos[u]/4 for u in D.verts),'sum xi',sumxi,'sum eta',sumeta,'sum xi+eta',sumxi+sumeta)
