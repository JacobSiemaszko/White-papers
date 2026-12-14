import sys
line="9 bcde,aefgc,abghd,achie,adifb,beig,bfihc,cgid,dhgfe"
n=int(line.split()[0]); rot=[[ord(ch)-97 for ch in r] for r in line.split()[1].split(',')]
v=1
ring=rot[v]; keep=ring+[u for u in range(n) if u!=v and u not in ring]
idx={u:i for i,u in enumerate(keep)}; m=len(keep)
adjs=[set(r) for r in rot]
Nb=[sorted(idx[w] for w in adjs[u] if w!=v) for u in keep]
print('ring vertices (n0..n4):',[chr(97+u) for u in ring],' interior:',[chr(97+u) for u in keep[5:]])
for i,u in enumerate(keep): print('  ',chr(97+u),'deg in T',len(rot[u]),'nbrs in D:',[chr(97+keep[j]) for j in Nb[i]])
cols=[]; col=[-1]*m
def rec(i,mx):
    if i==m: cols.append(tuple(col)); return
    used={col[u] for u in Nb[i] if u<i}
    for c in range(min(mx+1,3)+1):
        if c not in used:
            col[i]=c; rec(i+1,max(mx,c)); col[i]=-1
rec(0,-1)
def comp(c,a,c1,c2):
    seen={a}; st=[a]
    while st:
        x=st.pop()
        for y in Nb[x]:
            if y not in seen and c[y] in (c1,c2): seen.add(y); st.append(y)
    return seen
def special(c):
    r=c[:5]
    if len(set(r))!=4: return None
    for j in range(5):
        if r[(j-1)%5]==r[(j+1)%5]: return j
def show(c):
    j=special(c)
    if j is None:
        r=c[:5]; u=[t for t in range(5) if r.count(r[t])==1][0]
        mp={c[u]:'a',c[(u+1)%5]:'b',c[(u+2)%5]:'c'}; 
        for x in range(4):
            if x not in mp: mp[x]='d'
        return 'GOOD alone=%d '%u+''.join(mp[x] for x in c[:5])+' | '+''.join(mp[x] for x in c[5:])
    mp={c[j]:'a',c[(j+1)%5]:'b',c[(j+2)%5]:'c',c[(j+3)%5]:'d'}
    x1=((j+2)%5) in comp(c,j,c[j],c[(j+2)%5]); x2=((j+3)%5) in comp(c,j,c[j],c[(j+3)%5])
    t={(1,1):'C',(1,0):'B1',(0,1):'B2',(0,0):'A'}[(int(x1),int(x2))]
    return 'BAD special=%d type %-2s '%(j,t)+''.join(mp[x] for x in c[:5])+' | '+''.join(mp[x] for x in c[5:])
for c in cols: print(show(c))
