# For locked runs: where do the single interior-chain swaps of the run members lead? (orbit number, position in orbit, type)
import sys, subprocess, itertools
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4')
from orbits import D5
from lib import canon
from classorb import orbits_of
from runs import chains
args=sys.argv[1].split(); want=int(sys.argv[2])
out=subprocess.run(['/home/claude/bin_plantri']+args,capture_output=True,text=True).stdout
gi=-1
for line in out.splitlines():
    parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
    for v in range(n):
        if len(rot[v])!=5: continue
        gi+=1
        if gi!=want: continue
        d=D5(line,v); typ={c:d.typ(c) for c in d.cols}
        nb={c:[d.move(c,i)[0] for i in d.info(c)[2]] for c in d.cols}
        orbs=orbits_of(d,d.cols,nb); where={}
        code={'A':'a','B':'b','C':'c','G0':'0','G1':'1','G2':'2'}
        for oi,o in enumerate(orbs):
            for pi,c in enumerate(o): where[c]=(oi,pi)
        for oi,o in enumerate(orbs):
            s=''.join(code[typ[c]] for c in o)
            print('orbit',oi,s)
            for pi,c in enumerate(o):
                ch=chains(d,c)
                if not ch: continue
                res=[]
                for (k,l),K in ch:
                    l2=list(c)
                    for x in K: l2[x]=k+l-l2[x]
                    c2=canon(tuple(l2)); j=d.info(c)[1]; role={c[j]:'s',c[(j+1)%5]:'t',c[(j+2)%5]:'u',c[(j+3)%5]:'w'} if d.info(c)[0]=='B' else {}
                    name=''.join(sorted(role.get(k,'?')+role.get(l,'?')))
                    res.append('%s|%d->o%d.%d%s'%(name,len(K),where[c2][0],where[c2][1],code[typ[c2]]))
                print('    pos %2d %s class %s%d: %s'%(pi,code[typ[c]],d.info(c)[0],d.info(c)[1],'  '.join(res)))
