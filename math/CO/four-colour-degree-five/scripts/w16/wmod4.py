import sys, subprocess
from orbtest import analyse
from collections import Counter
args=sys.argv[1:]
out=subprocess.run(['/home/claude/bin_plantri']+args,capture_output=True,text=True).stdout
tab=Counter()
for line in out.splitlines():
    parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
    for v in range(n):
        if len(rot[v])!=5: continue
        for (g,b,egb,ebb,egg) in analyse(line,v):
            W=(egb-ebb-2*egg)//5; L=g+b
            tab[(W%4, egg%2, L%2, (ebb//2)%2, (egb//2)%2)]+=1
print(args)
for k,v in sorted(tab.items()): print("  W mod 4 = %d, J mod 2 = %d, L mod 2 = %d, (E_bb/2) mod 2 = %d, runs mod 2 = %d : %d"%(k+(v,)))
