import sys, subprocess
from orbits import D5
from collections import defaultdict
def analyse(line,v,base=97):
    d=D5(line,v,base); nb={}
    for c in d.cols:
        k,j,sing,x=d.info(c); nb[c]=[d.move(c,i)[0] for i in sing]
    seen=set(); res=[]
    for c in d.cols:
        if c in seen: continue
        comp=[]; st=[c]; seen.add(c)
        while st:
            u=st.pop(); comp.append(u)
            for w in nb[u]:
                if w not in seen: seen.add(w); st.append(w)
        good=sum(d.info(u)[0]=='P' for u in comp); bad=len(comp)-good
        egb=ebb=egg=0
        for u in comp:
            for w in nb[u]:
                a,b=d.info(u)[0],d.info(w)[0]
                if a=='P' and b=='P': egg+=1
                elif a=='B' and b=='B': ebb+=1
                else: egb+=1
        egb//=2; ebb//=2; egg//=2
        assert (egb-ebb-2*egg)%5==0 and 3*good-bad==3*egg+egb-ebb
        res.append((good,bad,egb,ebb,egg))
    return res
if __name__=="__main__":
    args=sys.argv[1:]
    out=subprocess.run(['/home/claude/bin_plantri']+args,capture_output=True,text=True).stdout
    cases=0; neg_mixed=0; orbs=0; pure_bad=0; pure_bad_len=0; minmixed=None; hist=defaultdict(int)
    for line in out.splitlines():
        parts=line.split(); n=int(parts[0]); rot=parts[1].split(',')
        for v in range(n):
            if len(rot[v])!=5: continue
            cases+=1
            for (g,b,egb,ebb,egg) in analyse(line,v):
                orbs+=1; q=(3*g-b)//5
                if g==0: pure_bad+=1; pure_bad_len+=b
                else:
                    hist[q]+=1
                    if q<0: neg_mixed+=1; print("NEGATIVE MIXED ORBIT",line,v,(g,b,egb,ebb,egg))
    print(args,"cases",cases,"orbits",orbs,"pure bad cycles",pure_bad,"(colourings",pure_bad_len,") mixed orbits with Q<0:",neg_mixed)
    print("  mixed-orbit Q~ histogram:",dict(sorted(hist.items())))
