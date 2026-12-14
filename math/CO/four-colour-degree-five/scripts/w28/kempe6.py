# Direct check of Kempe's argument with six or seven colours on hexagon-ring disks D = T - v:
#  (1) every colouring with five distinct ring colours has at most 2 linked diagonals,
#  (2) sum over such colourings of (number of unlinked diagonals) = number of (ring-4-coloured colouring, colour x not on ring) whose equal pair is not linked by a t-x chain.
import subprocess, sys, itertools
def parse(line):
    n,s=line.split(); return [[ord(c)-97 for c in w] for w in s.split(',')]
def comp(adj,col,start,cols):
    seen={start}; st=[start]
    while st:
        u=st.pop()
        for w in adj[u]:
            if w not in seen and col[w] in cols: seen.add(w); st.append(w)
    return seen
def run(rot,v,lam):
    ring=rot[v]; verts=[u for u in range(len(rot)) if u!=v]; order=ring+[u for u in verts if u not in ring]
    adj={u:[w for w in rot[u] if w!=v] for u in verts}
    col={}; res=dict(E=0,B=0,sumU=0,maxlinked=0,unl=0)
    def rec(i):
        if i==len(order):
            rc=[col[r] for r in ring]; k=len(set(rc))
            if k==6:
                res['E']+=1; linked=0
                for a in range(6):
                    for b in range(a+2,6):
                        if (a,b)==(0,5): continue
                        p,q=ring[a],ring[b]
                        if q in comp(adj,col,p,{col[p],col[q]}): linked+=1
                res['maxlinked']=max(res['maxlinked'],linked); res['sumU']+=9-linked
            elif k==5:
                res['B']+=1
                pr=[(a,b) for a in range(6) for b in range(a+1,6) if rc[a]==rc[b]][0]; p,q=ring[pr[0]],ring[pr[1]]
                for x in range(lam):
                    if x not in rc and q not in comp(adj,col,p,{col[p],x}): res['unl']+=1
            return
        u=order[i]; used={col[w] for w in adj[u] if w in col}
        for c in range(lam):
            if c not in used:
                col[u]=c; rec(i+1); del col[u]
    rec(0); return res
n=int(sys.argv[1]); lam=int(sys.argv[2]); tri=subprocess.run(f"/home/claude/bin_plantri -a {n} 2>/dev/null",shell=True,capture_output=True,text=True).stdout.splitlines()
cases=0; ok=0; worst=0
for line in tri:
    rot=parse(line)
    for v in range(len(rot)):
        if len(rot[v])==6:
            r=run(rot,v,lam); cases+=1; worst=max(worst,r['maxlinked'])
            if r['sumU']==r['unl'] and 6*r['E']<=(lam-5)*r['B']: ok+=1
print("n=%d lambda=%d: cases %d, identity and inequality hold in %d, largest number of linked diagonals seen %d"%(n,lam,cases,ok,worst))
