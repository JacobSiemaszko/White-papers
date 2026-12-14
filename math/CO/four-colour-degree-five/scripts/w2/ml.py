# Multi-hole law (candidate strengthened induction hypothesis), derived this session:
#   for a planar triangulation T and ANY independent set S of vertices,
#       sum over 4-colourings c of T - S of   prod_{x in S} ( a_x(c) - 2^(3-deg x) )   >=  0,
#   a_x(c) = number of colours not used on the neighbours of x.
# |S| = 1 is the fraction law. The family is closed under putting a vertex back:
#   Law_S(T - S') follows from the laws for S and S+x on the smaller graph.
import sys, subprocess, itertools
from collections import Counter
def indep_sets(n,adj,maxk):
    out=[]
    def rec(start,cur,banned):
        if cur: out.append(tuple(cur))
        if len(cur)==maxk: return
        for x in range(start,n):
            if x not in banned: rec(x+1,cur+[x],banned|adj[x]|{x})
    rec(0,[],set()); return out
def corr(n,adj,S):
    Sset=set(S); order=[y for y in range(n) if y not in Sset]
    # order with many coloured neighbours first
    seen=[order[0]]
    while len(seen)<len(order):
        seen.append(max((y for y in order if y not in seen),key=lambda y:len(adj[y]&set(seen))))
    order=seen; col={}; tot=[0]
    wt=[(x,sorted(adj[x]),1<<(len(adj[x])-3)) for x in S]
    def rec(i,mx):
        if i==len(order):
            p=1
            for x,nb,sc in wt:
                p*=sc*(4-len({col[y] for y in nb}))-1
                if p==0: return
            tot[0]+=p; return
        y=order[i]; used={col[z] for z in adj[y] if z in col}
        for c in range(min(mx+1,3)+1):
            if c not in used: col[y]=c; rec(i+1,max(mx,c)); del col[y]
    rec(0,-1); return tot[0]
import __main__
if __name__=='__main__':
    st=Counter(); worst={}
    maxk=int(sys.argv[2])
    for n in range(5,int(sys.argv[1])+1):
        out=subprocess.run(["/home/claude/bin_plantri","-a",str(n)],capture_output=True,text=True).stdout.strip().split("\n")
        for line in out:
            nn,rest=line.split(); nn=int(nn); adj=[set(ord(c)-97 for c in s) for s in rest.split(",")]
            for S in indep_sets(nn,adj,maxk):
                v=corr(nn,adj,S); k=len(S); st[(k,"cases")]+=1
                if v<0:
                    st[(k,"VIOLATED")]+=1
                    if k not in worst or v<worst[k][0]: worst[k]=(v,line,S,[len(adj[x]) for x in S])
                elif v==0: st[(k,"zero")]+=1
    for k in sorted({k for k,_ in st}):
        print("|S|=%d: cases=%d  violated=%d  equal to zero=%d"%(k,st[(k,"cases")],st[(k,"VIOLATED")],st[(k,"zero")]))
    for k,w in worst.items(): print("  worst |S|=%d:"%k,w)
    