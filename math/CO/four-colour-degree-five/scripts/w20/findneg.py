# Find degree-5 cases that contain a particle orbit with a good colouring and bad > 3*good ("negative mixed orbit"); print "CASE v line".
import sys, subprocess
sys.path.insert(0,'/home/claude/w16'); sys.path.insert(0,'/home/claude/w4')
from orbtest import analyse
out=subprocess.run(['/home/claude/bin_plantri']+sys.argv[1].split(),capture_output=True,text=True).stdout
for line in out.splitlines():
    parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
    for v in range(n):
        if len(rot[v])!=5: continue
        for (g,b,egb,ebb,egg) in analyse(line,v):
            if g>0 and b>3*g:
                print('CASE',v,line,flush=True); print('  orbit good',g,'bad',b,'free',egb,'rot',ebb,'jumps',egg,flush=True)
