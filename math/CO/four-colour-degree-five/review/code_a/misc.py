exec(open('/tmp/review_a/extra.py').read())
import subprocess
def interior_chains(case, col, c1, c2):
    seen=set(); k=0; ring=set(case.ring)
    for u in case.verts:
        if col[u] in (c1,c2) and u not in seen:
            S=case.chain(col,u,c1 if col[u]==c2 else c2); seen|=S
            if not (S & ring): k+=1
    return k
def deepstats(args):
    out = subprocess.run(['/home/claude/bin_plantri','-a']+args,capture_output=True,text=True).stdout.split('\n')
    st=defaultdict(int); maxr=0
    for line in out:
        line=line.strip()
        if not line or not line[0].isdigit(): continue
        n,adj=parse(line)
        for v in range(n):
            if len(adj[v])!=5: continue
            case=Case(n,adj,v); cols=case.colourings(); idx={c:i for i,c in enumerate(cols)}
            # recompute deep quickly
            r=case.ring; rot={}; locked=set(); good=bad=0
            for i,col in enumerate(cols):
                t,j=case.classify(col)
                if t=='G': good+=1; continue
                bad+=1
                n0,n1,n2,n3,n4=[r[(j+k)%5] for k in range(5)]
                ac = n2 in case.chain(col,n0,col[n2]); ad = n3 in case.chain(col,n0,col[n3])
                if ac: rot[i]=idx[case.swap(col,case.chain(col,n1,col[n3]),col[n1],col[n3])]
                if ac and ad: locked.add(i)
            maxr=max(maxr,bad/good)
            inv={w:u for u,w in rot.items()}
            for i in locked:
                if rot[i] in locked and inv[i] in locked:
                    st['deep']+=1
                    col=cols[i]; t,j=case.classify(col)
                    n0,n1,n2,n3,n4=[r[(j+k)%5] for k in range(5)]
                    a,b,c,d=col[n0],col[n1],col[n2],col[n3]
                    x=interior_chains(case,col,a,b)+interior_chains(case,col,c,d)
                    y=sum(interior_chains(case,col,p,q) for p in range(4) for q in range(p+1,4))
                    if x==0: st['deep_Xrigid']+=1
                    if y==0: st['deep_rigid_all']+=1
    print(args, dict(st), 'max bad/good %.3f'%maxr)
for a in (['9'],['10'],['11'],['12'],['-m5','17'],['-m5','18']): deepstats(a)
