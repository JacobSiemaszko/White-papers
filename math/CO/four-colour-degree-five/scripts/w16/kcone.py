# Kempe-consistency cone on a ring of n (Dvorak-Lidicky style, one colour split + colour symmetry) and LP proofs of linear inequalities.
import itertools, sys
import numpy as np
from scipy.optimize import linprog
class Ring:
    def __init__(s,n):
        s.n=n; s.W=[]; 
        def rec(w):
            if len(w)==n:
                if w[0]!=w[-1]: s.W.append(tuple(w))
                return
            for c in range(4):
                if not w or w[-1]!=c: rec(w+[c])
        rec([]); s.widx={w:i for i,w in enumerate(s.W)}
        s.classes=sorted(set(s.canon(w) for w in s.W)); s.cidx={c:i for i,c in enumerate(s.classes)}
        s.members={c:[] for c in s.classes}
        for w in s.W: s.members[s.canon(w)].append(w)
        s.orbits={}
        for w in s.W:
            for ch in s.chain_structures(w):
                mem=[]
                for S in itertools.product([0,1],repeat=len(ch)):
                    pos=[i for b,t in zip(ch,S) if t for i in b]; mem.append(s.swap(w,pos))
                s.orbits[(frozenset(mem),frozenset(ch))]=mem
    @staticmethod
    def canon(w):
        m={}; return tuple(m.setdefault(c,len(m)) for c in w)
    @staticmethod
    def swap(w,pos):
        w=list(w)
        for i in pos: w[i]=w[i]^1
        return tuple(w)
    def runs_of(s,w):
        n=s.n; t=[c>>1 for c in w]
        if len(set(t))==1: return [list(range(n))],[t[0]]
        st=next(i for i in range(n) if t[i]!=t[i-1]); runs=[];types=[];i=st;cnt=0
        while cnt<n:
            r=[i%n]; cnt+=1
            while cnt<n and t[(i+1)%n]==t[i%n]: i+=1; r.append(i%n); cnt+=1
            runs.append(r); types.append(t[r[0]]); i+=1
        return runs,types
    def chain_structures(s,w):
        runs,types=s.runs_of(w)
        if len(runs)==1: return [[tuple(sorted(runs[0]))]]
        r=len(runs); res=[]
        for p in ncp(r):
            if len(p)!=r//2+1: continue
            if any(len(set(types[i] for i in b))>1 for b in p): continue
            res.append([tuple(sorted(sum((runs[i] for i in b),[]))) for b in p])
        return res
    def prove(s,f,extra=None,lam_bound=None):
        """f: dict class->coef. extra: list of dicts (functionals G_l); find lambda>=0 with f - sum lambda_l G_l >= 0 on the cone.
        returns (feasible, lambdas, z)"""
        extra=extra or []; L=len(extra); nv=L+len(s.W)
        A_ub=[];b_ub=[]
        for key,mem in s.orbits.items():
            row=np.zeros(nv)
            for w in mem: row[L+s.widx[w]]-=1
            A_ub.append(row); b_ub.append(0)
        if lam_bound is not None and L:
            row=np.zeros(nv); row[:L]=1; A_ub.append(row); b_ub.append(lam_bound)
        A_eq=[];b_eq=[]
        for c in s.classes:
            row=np.zeros(nv)
            for w in s.members[c]: row[L+s.widx[w]]=1
            for li,g in enumerate(extra): row[li]=g.get(c,0)
            A_eq.append(row); b_eq.append(f.get(c,0))
        cost=np.zeros(nv); cost[:L]=1
        res=linprog(cost,A_ub=np.array(A_ub),b_ub=b_ub,A_eq=np.array(A_eq),b_eq=b_eq,bounds=[(0,None)]*L+[(None,None)]*len(s.W),method="highs")
        return res.status==0,(res.x[:L] if res.status==0 else None),(res.x[L:] if res.status==0 else None)
_ncp={}
def ncp(m):
    if m in _ncp: return _ncp[m]
    res=[]
    def ok(blocks):
        for x in blocks:
            for y in blocks:
                if x is y: continue
                for a,b in itertools.combinations(x,2):
                    if any(a<e<b for e in y) and any(e<a or e>b for e in y): return False
        return True
    def rec(i,blocks):
        if i==m: res.append([tuple(b) for b in blocks]); return
        for bi in range(len(blocks)):
            nb=[list(x) for x in blocks]; nb[bi].append(i)
            if ok(nb): rec(i+1,nb)
        rec(i+1,[list(x) for x in blocks]+[[i]])
    rec(0,[]); _ncp[m]=res; return res
if __name__=="__main__":
    R4=Ring(4); print("ring 4: classes",R4.classes,"orbits",len(R4.orbits))
    half={c:(1 if len(set(c))<4 else -1) for c in R4.classes}
    print(" half law provable:",R4.prove(half)[0])
    ident={(0,1,2,3):1,(0,1,0,1):1,(0,1,0,2):-1,(0,1,2,1):-1}
    print(" identity abcd+abab=abac+abcb provable (both signs):",R4.prove(ident)[0],R4.prove({k:-v for k,v in ident.items()})[0])
    print(" false statement abab>=abcd provable:",R4.prove({(0,1,0,1):1,(0,1,2,3):-1})[0])
    R5=Ring(5); print("ring 5: classes",len(R5.classes),"orbits",len(R5.orbits))
    quarter={c:(3 if len(set(c))==3 else -1) for c in R5.classes}
    print(" quarter law provable:",R5.prove(quarter)[0])
    # Kempe identity P_u - B_{u+2} - B_{u+3} independent of u
    def cls5(c):
        if len(set(c))==3:
            u=[i for i in range(5) if list(c).count(c[i])==1][0]; return ('P',u)
        j=[i for i in range(5) if c[(i+1)%5]==c[(i+4)%5]][0]; return ('B',j)
    def omega(u,sign=1): 
        return {c:sign*(1 if cls5(c)==('P',u) else (-1 if cls5(c) in (('B',(u+2)%5),('B',(u+3)%5)) else 0)) for c in R5.classes}
    f={c:omega(0)[c]-omega(1)[c] for c in R5.classes}
    print(" omega_0 = omega_1 provable (both signs):",R5.prove(f)[0],R5.prove({k:-v for k,v in f.items()})[0])
    f2={c:(1 if cls5(c)[0]=='B' else 0)+3*omega(0)[c] for c in R5.classes}
    print(" sum B + 3 omega >= 0 provable:",R5.prove(f2)[0])
