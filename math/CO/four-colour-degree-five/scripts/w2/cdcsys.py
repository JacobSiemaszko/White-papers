# The potential system from the cycle-double-cover proof, for nowhere-zero Z_2^k flows on cubic graphs:
#   t_u + t_v + eps_e * f(e) = f(next edge at u) + f(next edge at v)      (unknowns t_v in Z_2^k, eps_e in Z_2)
# k=3: always solvable (that is the CDC proof). Husek-Samal (2026): solvable for every flow and every k  <=>  planar.
import random, itertools, sys
random.seed(1)
def petersen():
    E=[(i,(i+1)%5) for i in range(5)]+[(i,i+5) for i in range(5)]+[(5+i,5+(i+2)%5) for i in range(5)]
    return 10,E
def flower(k=5):
    E=[];a=lambda i:4*i;b=lambda i:4*i+1;c=lambda i:4*i+2;d=lambda i:4*i+3
    for i in range(k):
        E+=[(a(i),b(i)),(a(i),c(i)),(a(i),d(i)),(b(i),b((i+1)%k))]
        if i<k-1: E+=[(c(i),c(i+1)),(d(i),d(i+1))]
    E+=[(c(k-1),d(0)),(d(k-1),c(0))]
    return 4*k,E
def k33(): return 6,[(i,3+j) for i in range(3) for j in range(3)]
def prism(m): return 2*m,[(i,(i+1)%m) for i in range(m)]+[(m+i,m+(i+1)%m) for i in range(m)]+[(i,m+i) for i in range(m)]
def mobius(m): return 2*m,[(i,(i+1)%(2*m)) for i in range(2*m)]+[(i,i+m) for i in range(m)]
def heawood(): return 14,[(i,(i+1)%14) for i in range(14)]+[(i,(i+5)%14) for i in range(0,14,2)]
def dodeca():
    E=[(i,(i+1)%5) for i in range(5)]+[(i,5+i) for i in range(5)]
    E+=[(5+i,10+i) for i in range(5)]+[(5+i,10+(i+4)%5) for i in range(5)]
    E+=[(10+i,15+i) for i in range(5)]+[(15+i,15+(i+1)%5) for i in range(5)]
    return 20,E
def cycle_basis(n,E):
    adj=[[] for _ in range(n)]
    for i,(u,v) in enumerate(E): adj[u].append((v,i)); adj[v].append((u,i))
    par={0:(None,None)}; order=[0]; tree=set()
    for u in order:
        for v,i in adj[u]:
            if v not in par: par[v]=(u,i); order.append(v); tree.add(i)
    def path(u):
        s=set()
        while par[u][0] is not None: s^={par[u][1]}; u=par[u][0]
        return s
    B=[]
    for i,(u,v) in enumerate(E):
        if i not in tree: B.append(path(u)^path(v)^{i})
    return B
def rand_flow(n,E,k,B,tries=2000):
    for _ in range(tries):
        f=[0]*len(E)
        for bit in range(k):
            S=set()
            for c in B:
                if random.random()<0.5: S^=c
            for i in S: f[i]|=1<<bit
        if all(f): return f
    return None
def solvable(n,E,k,f):
    inc=[[] for _ in range(n)]
    for i,(u,v) in enumerate(E): inc[u].append(i); inc[v].append(i)
    nxt=lambda u,i: inc[u][(inc[u].index(i)+1)%3]
    nv=n*k+len(E); rows=[]
    for i,(u,v) in enumerate(E):
        rhs=f[nxt(u,i)]^f[nxt(v,i)]
        for bit in range(k):
            r=(1<<(u*k+bit))|(1<<(v*k+bit))
            if f[i]>>bit&1: r|=1<<(n*k+i)
            if rhs>>bit&1: r|=1<<nv
            rows.append(r)
    # gaussian elimination over F_2
    piv={}
    for r in rows:
        while r:
            low=r&-r
            if low==1<<nv: return False
            # pivot on highest variable bit below nv
            hb=(r&((1<<nv)-1)).bit_length()-1
            if hb<0: return False
            if hb in piv: r^=piv[hb]
            else: piv[hb]=r; break
    return True
if __name__=="__main__":
    G={"prism6 (planar)":prism(6),"dodecahedron (planar)":dodeca(),"K33 (non-planar, colourable)":k33(),"Heawood (non-planar, colourable)":heawood(),"Mobius ladder 8 (non-planar, colourable)":mobius(4),
       "Petersen (snark)":petersen(),"flower J5 (snark)":flower(5),"flower J7 (snark)":flower(7)}
    for name,(n,E) in G.items():
        assert all(sum(1 for e in E if v in e)==3 for v in range(n)),name
        B=cycle_basis(n,E); out=[]
        for k in (2,3,4,5):
            tot=bad=0
            for _ in range(400):
                f=rand_flow(n,E,k,B,tries=300 if k>2 else 3000)
                if f is None: break
                tot+=1; bad+=not solvable(n,E,k,f)
            out.append("k=%d: %s"%(k,("no nowhere-zero flow found" if tot==0 else "%d/%d unsolvable"%(bad,tot))))
        print("%-42s %s"%(name,"   ".join(out)))
