import sys
def parse(line):
    n, rest = line.split()
    return int(n), [[ord(ch) - 97 for ch in part] for part in rest.split(',')]
tot = eq = 0; zero=0
for line in sys.stdin:
    line=line.strip()
    if not line or not line[0].isdigit(): continue
    n, adj = parse(line)
    deg=[len(a)%2 for a in adj]
    col=[None]*n; cnt=[0,0]
    def rec(i,mx):
        if i==n:
            o=[0]*4
            for u in range(n):
                if deg[u]: o[col[u]]^=1
            assert len(set(o[:mx+1]))==1 and (mx==3 or o[3]==o[0] or True)
            cnt[o[0]]+=1; return
        used={col[w] for w in adj[i] if w<i}
        for c in range(min(mx+1,3)+1):
            if c not in used:
                col[i]=c; rec(i+1,max(mx,c))
        col[i]=None
    rec(0,-1)
    tot+=1
    if cnt[0]==cnt[1]:
        if cnt[0]==0: zero+=1
        else: eq+=1
print('triangulations',tot,'even==odd (nonzero)',eq)
