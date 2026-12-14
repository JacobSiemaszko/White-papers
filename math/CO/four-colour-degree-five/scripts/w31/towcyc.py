# Print the pure rotation cycles at the pole of a tower in tower coordinates (rings R0..R_{k-1}, S), with the image under omega.
import sys
sys.path.insert(0,'/home/claude/w25')
from arcs import D5, sigma, sigma_inv, omega
from lib import canon
k=int(sys.argv[1]); n=5*k+2
line=[l.strip() for l in open('/home/claude/w13/towers.txt') if l.strip() and int(l.split()[0])==n][0]
d=D5(line,0,base=48); typ={c:d.typ(c) for c in d.cols}
rot0=[ord(ch)-48 for ch in line.split()[1].split(',')[0]]
keep=rot0+[u for u in range(n) if u!=0 and u not in rot0]; idx={u:i for i,u in enumerate(keep)}
def show(c):
    rings=[''.join(str(c[idx[1+5*r+i]]) for i in range(5)) for r in range(k)]
    return ' '.join(rings)+' S'+str(c[idx[1+5*k]])
def relabel(c):
    # relabel colours so that ring R0 read from the special vertex is (0,1,2,3,1): s=0,t=1,u=2,w=3
    kind,j,sing,x=d.info(c)
    if kind!='B': return c
    m={c[j]:0,c[(j+1)%5]:1,c[(j+2)%5]:2,c[(j+3)%5]:3}
    return tuple(m[y] for y in c)
seen=set(); shown=0
for c0 in d.cols:
    if typ[c0]!='C' or c0 in seen: continue
    cyc=[c0]; x=sigma(d,c0)
    while x!=c0 and typ[x]=='C': cyc.append(x); x=sigma(d,x)
    seen|=set(cyc)
    if x!=c0: continue
    print("pure cycle of length",len(cyc),"(colours renamed so that R0 from the special vertex reads s,t,u,w,t = 0,1,2,3,1; R0 is listed as R0[0..4], D5 ring index n_i = R0[-i])")
    for i,c in enumerate(cyc[:10]):
        kind,j,sing,x=d.info(c); o=omega(d,c)
        print("%2d special n_%d=R0[%d]  %s   omega: %s -> %s"%(i,j,(-j)%5,show(relabel(c)),typ[o],show(relabel(o)) if typ[o] in 'ABC' else show(o)))
    shown+=1
    if shown>=2: break
