import sys,collections
def circuits(n):
    arcs={v:[w for w in range(n) if w!=v] for v in range(n)}
    used=set(); res=collections.Counter(); M=n*(n-1)
    def dfs(v,t,last,exc):
        if t==M:
            res[tuple(exc)]+=1; return
        for w in arcs[v]:
            if (v,w) in used: continue
            used.add((v,w))
            if w==0: dfs(w,t+1,t+1,exc+[t+1-last])
            else: dfs(w,t+1,last,exc)
            used.discard((v,w))
    dfs(0,0,0,[]); return res
n=int(sys.argv[1]); c=circuits(n); tot=sum(c.values())
EN=collections.Counter()
for k,m in c.items():
    for L in k: EN[L]+=m
print(n,"circuits",tot,{L:round(EN[L]/tot,6) for L in sorted(EN)})
