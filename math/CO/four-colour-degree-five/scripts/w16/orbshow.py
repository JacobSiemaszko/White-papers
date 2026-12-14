import sys, subprocess
from orbits import D5
from collections import defaultdict
def seqs(line,v):
    d=D5(line,v); nb={}
    for c in d.cols:
        k,j,sing,x=d.info(c); nb[c]=[d.move(c,i)[0] for i in sing]
    seen=set(); res=[]
    for c in d.cols:
        if c in seen: continue
        path=[c]; seen.add(c); prev=None; cur=c
        while True:
            a,b=nb[cur]; nx=a if a!=prev else b
            if prev is None: nx=a
            prev,cur=cur,nx
            if cur==c: break
            seen.add(cur); path.append(cur)
        ty=[d.info(u) for u in path]
        s=''.join(('g' if t[0]=='P' else 'b')+str(t[1]) for t in ty)
        t2=''.join({'A':'a','B':'b','C':'c','G0':'0','G1':'1','G2':'2'}[d.typ(u)] for u in path)
        good=sum(t[0]=='P' for t in ty); bad=len(path)-good
        res.append((good,bad,t2,s))
    return res
if __name__=="__main__":
    args=sys.argv[1:-1]; want=sys.argv[-1]
    out=subprocess.run(['/home/claude/bin_plantri']+args,capture_output=True,text=True).stdout; shown=0
    for line in out.splitlines():
        parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
        for v in range(n):
            if len(rot[v])!=5: continue
            for (g,b,t2,s) in seqs(line,v):
                J=t2.count('2')+t2.count('1')//2; q=(3*g-b)//5; W=q-J
                if want=="tightJ" and q==0 and J>0 and shown<4: shown+=1; print(f"Q=0 J={J} W={W} len={len(t2)}: {t2}\n      classes {s}")
                if want=="J3" and J==3 and W==-2 and shown<3: shown+=1; print(f"J=3 W=-2 Q={q} len={len(t2)}: {t2}\n      classes {s}")
                if want=="W4" and J==0 and W==4 and shown<3: shown+=1; print(f"J=0 W=4 len={len(t2)}: {t2}\n      classes {s}")
