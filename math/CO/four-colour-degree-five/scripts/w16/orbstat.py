import sys, subprocess
from orbtest import analyse
from collections import defaultdict
args=sys.argv[1:]
out=subprocess.run(['/home/claude/bin_plantri']+args,capture_output=True,text=True).stdout
st=defaultdict(int); mn=defaultdict(lambda:10**9)
for line in out.splitlines():
    parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
    for v in range(n):
        if len(rot[v])!=5: continue
        for (g,b,egb,ebb,egg) in analyse(line,v):
            W=(egb-ebb-2*egg)//5
            kind='pureB' if g==0 else ('pureG' if b==0 else 'mixed')
            st[(kind,W,egg)]+=1
            if kind=='mixed': mn[egg]=min(mn[egg],W)
print(args)
print(" (kind, W, J): count ->", {k:v for k,v in sorted(st.items()) if k[0]!='mixed'})
print(" mixed: min W for each J:",dict(sorted(mn.items())))
print(" mixed with J=0: W histogram:",{k[1]:v for k,v in sorted(st.items()) if k[0]=='mixed' and k[2]==0})
