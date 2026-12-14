# Refined Kempe statistics on the 5-ring for all (T, v) with deg v = 5.
import sys, subprocess
from collections import Counter, defaultdict

def parse(line):
    parts=line.split(); n=int(parts[0])
    rot=[[ord(ch)-97 for ch in r] for r in parts[1].split(',')]
    return n,rot

def stats(n,rot,v):
    ring=rot[v]
    keep=ring+[u for u in range(n) if u!=v and u not in ring]
    idx={u:i for i,u in enumerate(keep)}; m=len(keep)
    adjs=[set(r) for r in rot]
    N=[sorted(idx[w] for w in adjs[u] if w!=v) for u in keep]
    col=[-1]*m
    bad=Counter(); good=Counter()
    def joined(a,b):
        ca,cb=col[a],col[b]
        seen={a}; st=[a]
        while st:
            x=st.pop()
            if x==b: return 1
            for y in N[x]:
                if y not in seen and (col[y]==ca or col[y]==cb):
                    seen.add(y); st.append(y)
        return 0
    def rec(i,mx):
        if i==m:
            r=col[:5]; rc=len(set(r))
            if rc==4:
                # find j: the vertex whose two neighbours share a colour
                for j in range(5):
                    if r[(j-1)%5]==r[(j+1)%5]: break
                n0,n1,n2,n3,n4=[(j+t)%5 for t in range(5)]
                x1=joined(n0,n2); x2=joined(n0,n3); y1=joined(n1,n3); y2=joined(n4,n2)
                bad[(x1,x2,y1,y2)]+=1
            else:
                for u in range(5):
                    if r.count(r[u])==1: break
                n0,n1,n2,n3,n4=[(u+t)%5 for t in range(5)]
                # 4th colour d: joined through d
                d=[c for c in range(4) if c not in r][0]
                def jd(a,b,dc):
                    ca=col[a]; seen={a}; st=[a]
                    while st:
                        x=st.pop()
                        if x==b: return 1
                        for y in N[x]:
                            if y not in seen and (col[y]==ca or col[y]==dc):
                                seen.add(y); st.append(y)
                    return 0
                p1=jd(n1,n3,d); p2=jd(n2,n4,d)
                r1=joined(n3,n0); r2=joined(n2,n0)
                good[(p1,p2,r1,r2)]+=1
            return
        used={col[u] for u in N[i] if u<i}
        for c in range(min(mx+1,3)+1):
            if c not in used:
                col[i]=c; rec(i+1,max(mx,c)); col[i]=-1
    rec(0,-1)
    return bad,good

BK=[(1,1,0,0),(1,0,0,0),(0,1,0,0),(1,0,0,1),(0,1,1,0),(0,0,0,0),(0,0,1,0),(0,0,0,1),(0,0,1,1)]
GK=[(1,1,0,0),(1,0,0,0),(0,1,0,0),(1,0,1,0),(0,1,0,1),(0,0,0,0),(0,0,1,0),(0,0,0,1),(0,0,1,1)]
if __name__=='__main__':
    lo,hi=int(sys.argv[1]),int(sys.argv[2])
    rows=set(); cases=0; viol=0; other=Counter()
    for n in range(lo,hi+1):
        out=subprocess.run(['/home/claude/bin_plantri','-a',str(n)],capture_output=True,text=True).stdout
        for line in out.splitlines():
            if not line.strip(): continue
            nn,rot=parse(line)
            for v in range(nn):
                if len(rot[v])!=5: continue
                b,g=stats(nn,rot,v); cases+=1
                for k in b:
                    if k not in BK: other[('b',k)]+=1
                for k in g:
                    if k not in GK: other[('g',k)]+=1
                vec=tuple(b[k] for k in BK)+tuple(g[k] for k in GK)
                rows.add(vec)
                C=b[(1,1,0,0)]; G0=sum(g[k] for k in GK if k[0]==0 and k[1]==0)
                if C>G0:
                    viol+=1
                    if viol<=5: print('C>G0:',line.strip(),chr(97+v),'C=',C,'G0=',G0,dict(b),dict(g))
    print('cases',cases,'distinct vectors',len(rows),'C>G0 violations',viol,'unexpected classes',dict(other))
    import pickle; pickle.dump(sorted(rows),open('refined_%d_%d.pkl'%(lo,hi),'wb'))
