# Along each particle orbit print type, Psi = psi(V_mu) - 3 (mu = marked colour: special colour if bad, absent colour if good),
# I_mu and the number of interior chains; and check phi = Psi - I_mu (phi = number of free particle moves) for every colouring.
import sys, subprocess, itertools
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4')
from orbits import D5
from classorb import orbits_of
from collections import Counter
def interior(d,c):
    out=[]
    for k,l in itertools.combinations(range(4),2):
        seen=set()
        for s0 in range(d.m):
            if s0 in seen or c[s0] not in (k,l): continue
            K={s0}; st=[s0]
            while st:
                x=st.pop()
                for y in d.N[x]:
                    if y not in K and c[y] in (k,l): K.add(y); st.append(y)
            seen|=K
            if all(x>=5 for x in K): out.append((k,l))
    return out
def data(d,c,typ,deg):
    k,j,sing,x=d.info(c)
    if k=='B': mu=c[j]
    else: mu=({0,1,2,3}-set(c[:5])).pop() if len(set(c[:5]))==3 else None
    V=[u for u in range(d.m) if c[u]==mu]
    Psi=2*len(V)+d.m-sum(deg[u] for u in V)-3
    ch=interior(d,c); I=sum(1 if mu in p else -1 for p in ch)
    phi={'A':2,'B':1,'C':0,'G0':2,'G1':1,'G2':0}[typ[c]]
    return Psi,I,len(ch),phi
if __name__=="__main__":
    args=sys.argv[1].split(); want=int(sys.argv[2]) if len(sys.argv)>2 else None; show=len(sys.argv)>3
    out=subprocess.run(['/home/claude/bin_plantri']+args,capture_output=True,text=True).stdout
    chk=Counter(); gi=-1
    for line in out.splitlines():
        parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
        for v in range(n):
            if len(rot[v])!=5: continue
            gi+=1
            d=D5(line,v); typ={c:d.typ(c) for c in d.cols}; deg=[len(x) for x in d.N]
            dat={c:data(d,c,typ,deg) for c in d.cols}
            for c in d.cols:
                Psi,I,io,phi=dat[c]; chk[(typ[c][0]=='G', phi==Psi-I)]+=1
            if show and (want is None or gi==want):
                nb={c:[d.move(c,i)[0] for i in d.info(c)[2]] for c in d.cols}
                print('case',gi,'n',n,'v',v)
                for o in orbits_of(d,d.cols,nb):
                    code={'A':'a','B':'b','C':'c','G0':'0','G1':'1','G2':'2'}
                    print('  ',''.join(code[typ[c]] for c in o)); print('     Psi ',[dat[c][0] for c in o]); print('     I_mu',[dat[c][1] for c in o]); print('     iota',[dat[c][2] for c in o])
    print('check phi = Psi - I_mu  (is_good, holds): count', sorted(chk.items()))
