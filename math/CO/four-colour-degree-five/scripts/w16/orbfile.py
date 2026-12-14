import sys
from orbtest import analyse
lines=[l for l in open(sys.argv[1]) if l.strip()]; base=int(sys.argv[2]); step=int(sys.argv[3]); maxcases=int(sys.argv[4])
cases=0; orbs=0; neg=0; pure=0; purelen=0; minq=10**9
for line in lines[::step]:
    parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
    for v in range(n):
        if len(rot[v])!=5: continue
        if cases>=maxcases: break
        cases+=1
        for (g,b,egb,ebb,egg) in analyse(line,v,base):
            orbs+=1; q=(3*g-b)//5
            if g==0: pure+=1; purelen+=b
            else:
                minq=min(minq,q)
                if q<0: neg+=1; print("NEGATIVE MIXED",line.strip(),v,(g,b,egb,ebb,egg))
print(sys.argv[1],"cases",cases,"orbits",orbs,"pure rotation cycles",pure,"colourings in them",purelen,"negative mixed",neg,"min Q mixed",minq)
