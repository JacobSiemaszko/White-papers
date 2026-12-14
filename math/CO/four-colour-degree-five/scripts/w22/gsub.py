# Which of the six canonical involutions are needed?  Role-labelled involutions on the 4-colourings of D (up to colour permutation):
#   for a split v in {X, Y, Z} (X = majority value of the ring edges, Y = value of the particle at leg j+1 (bad) / leg u (good), Z = the other particle)
#   and the pair of that split that contains the marked colour mu ("m") or the other pair ("o"): swap ALL chains of that pair that do not meet the ring.
# For several subsets S of these six, orbits of the group <sigma, tau_s : s in S> and the law bad <= 3*good on each orbit.
# usage: plantri ... | python3 gsub.py        or  python3 gsub.py CASEFILE
import sys, itertools
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4'); sys.path.insert(0,'/home/claude/w23')
from orbits import D5
from lib import canon
from gclass import chains_of_pair, swap, UF
from collections import Counter, defaultdict
NAMES=['Xm','Xo','Ym','Yo','Zm','Zo']
SUBSETS={'none':[], 'X':['Xm','Xo'], 'Y':['Ym','Yo'], 'Z':['Zm','Zo'], 'with mu':['Xm','Ym','Zm'], 'without mu':['Xo','Yo','Zo'],
         'Xm':['Xm'],'Xo':['Xo'],'X+Y':['Xm','Xo','Ym','Yo'],'X+Z':['Xm','Xo','Zm','Zo'],'Y+Z':['Ym','Yo','Zm','Zo'],'all':NAMES}
def roles(d,c):
    kind,j,sing,x=d.info(c); L=d.legs(c)
    if kind=='B':
        mu=c[j]; y=L[(j+1)%5]; z=L[(j+3)%5]
    else:
        mu=({0,1,2,3}-set(c[:5])).pop(); y=L[j]; z=L[(j-1)%5]
    out={}
    for nm,v in (('X',x),('Y',y),('Z',z)):
        out[nm+'m']=(mu,mu^v); rest=sorted({0,1,2,3}-{mu,mu^v}); out[nm+'o']=tuple(rest)
    return kind,out
def analyse(line,v):
    d=D5(line,v); idx=d.index; n=len(d.cols); good=[]; nb=[]; tau=[]
    for ci,c in enumerate(d.cols):
        kind,rp=roles(d,c); good.append(kind=='P')
        nb.append([idx[d.move(c,i)[0]] for i in d.info(c)[2]])
        t={}
        for nm in NAMES:
            k,l=rp[nm]; inner=[K for K in chains_of_pair(d,c,k,l) if min(K)>4]
            t[nm]=idx[swap(c,set().union(*inner),k,l)] if inner else ci
        tau.append(t)
    # check involutions
    for ci in range(n):
        for nm in NAMES:
            if tau[tau[ci][nm]][nm]!=ci: raise SystemExit('NOT AN INVOLUTION '+nm)
    res={}
    for name,S in SUBSETS.items():
        U=UF(n)
        for ci in range(n):
            for j in nb[ci]: U.u(ci,j)
            for nm in S: U.u(ci,tau[ci][nm])
        cl=defaultdict(lambda:[0,0])
        for ci in range(n): cl[U.f(ci)][0 if good[ci] else 1]+=1
        res[name]=list(cl.values())
    return res
if __name__=="__main__":
    src=sys.stdin if len(sys.argv)<2 else open(sys.argv[1])
    tot=defaultdict(Counter); ncase=0
    for ln in src:
        ln=ln.strip()
        if not ln: continue
        if ln.startswith('CASE'):
            _,v,rest=ln.split(' ',2); cases=[(rest.strip(),int(v))]
        else:
            parts=ln.split(); rot=parts[1].split(','); cases=[(ln,v) for v in range(len(rot)) if len(rot[v])==5]
        for line,v in cases:
            ncase+=1; r=analyse(line,v)
            for name,cl in r.items():
                tot[name]['classes']+=len(cl); tot[name]['neg']+=sum(b>3*a for a,b in cl); tot[name]['locked']+=sum(a==0 for a,b in cl)
    print('cases',ncase)
    for name in SUBSETS: print('  %-11s classes %7d  violating %5d  without good colouring %5d'%(name,tot[name]['classes'],tot[name]['neg'],tot[name]['locked']))
