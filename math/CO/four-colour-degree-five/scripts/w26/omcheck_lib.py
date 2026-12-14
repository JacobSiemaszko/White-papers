def xchains(d,c,x):
    comp=[-1]*d.m; k=0
    for s0 in range(d.m):
        if comp[s0]>=0: continue
        comp[s0]=k; st=[s0]
        while st:
            u=st.pop()
            for w in d.N[u]:
                if comp[w]<0 and (c[w]==c[u] or c[w]==c[u]^x): comp[w]=k; st.append(w)
        k+=1
    return comp,k
