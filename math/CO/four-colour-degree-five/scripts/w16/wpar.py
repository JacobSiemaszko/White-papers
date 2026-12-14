import sys, subprocess
from orbtest import analyse
from collections import defaultdict
args=sys.argv[1:]
out=subprocess.run(['/home/claude/bin_plantri']+args,capture_output=True,text=True).stdout
par=defaultdict(int); cases=0; lens=defaultdict(int)
for line in out.splitlines():
    parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
    for v in range(n):
        if len(rot[v])!=5: continue
        cases+=1
        for (g,b,egb,ebb,egg) in analyse(line,v):
            W=(egb-ebb-2*egg)//5; par[W%2]+=1; lens[(g+b)%2]+=1
print(args,"cases",cases,"W parity counts",dict(par),"orbit length parity",dict(lens))
