import itertools
V=[1,2,3,4,5,6]
E0={frozenset(e) for e in [(1,2),(2,3),(3,4),(4,5),(5,1),(2,6)]}
B0={4,5}
def press(E,B,v):
    N={v}|{w for e in E if v in e for w in e if w!=v}
    E=set(E)
    for a,b in itertools.combinations(sorted(N),2):
        e=frozenset((a,b)); E^={e}
    return E, B^N
res=[]
def dfs(E,B,w):
    if not E and not B: res.append(w); 
    for v in sorted(B):
        E2,B2=press(E,B,v); dfs(E2,B2,w+[v])
dfs(E0,B0,[])
print("successful words:",[''.join(map(str,w)) for w in res])
def lcs(a,b):
    import functools
    @functools.lru_cache(None)
    def f(i,j):
        if i==len(a) or j==len(b): return 0
        return f(i+1,j+1)+1 if a[i]==b[j] else max(f(i+1,j),f(i,j+1))
    return f(0,0)
a,b=res; print("indel distance:",len(a)+len(b)-2*lcs(tuple(a),tuple(b)))
