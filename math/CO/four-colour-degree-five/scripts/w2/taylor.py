# F_D(q) = sum_j B_j(q) - 3 S(q) as an exact integer polynomial in t = q-4.  Are all its coefficients >= 0 ?
import sys, subprocess
from collections import defaultdict, Counter
from ringpoly import ringdata
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def padd(a,b,c=1):
    r=[0]*max(len(a),len(b))
    for i,x in enumerate(a): r[i]+=x
    for i,y in enumerate(b): r[i]+=c*y
    return r
def falling(shift,k):      # (t-shift)(t-shift-1)...(k factors) as poly in t
    p=[1]
    for j in range(k): p=pmul(p,[-(shift+j),1])
    return p
stats=Counter(); worst=None; cases=0; ex=[]
for n in range(7,int(sys.argv[1])+1):
    out=subprocess.run(["/home/claude/bin_plantri","-a",str(n)],capture_output=True,text=True).stdout.strip().split("\n")
    for line in out:
        nn,rest=line.split(); nn=int(nn); rot=[[ord(c)-97 for c in s] for s in rest.split(",")]; adj=[set(r) for r in rot]
        for v in range(nn):
            if len(rot[v])!=5: continue
            P,B,S=ringdata(nn,adj,v,rot[v]); cases+=1
            F=[0]
            for j in range(5):
                for k,c in B[j].items(): F=padd(F,falling(0,k),c)
            for k,c in S.items(): F=padd(F,falling(1,k),-3*c)
            while len(F)>1 and F[-1]==0: F.pop()
            neg=[i for i,x in enumerate(F) if x<0]
            stats["all coefficients >= 0" if not neg else "some negative"]+=1
            if neg and len(ex)<3: ex.append((line,F))
            if len(ex)<6 and not neg and nn==9 and v==0 and len(F)>3: ex.append((line,F))
print("cases",cases,dict(stats))
for line,F in ex[:6]: print("  F(t) coefficients (constant first):",F)
