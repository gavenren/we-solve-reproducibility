"""(a) For every graph on 3..7 vertices (nauty-geng): has a K4 minor  <=>  treewidth > 2 (exact subset DP for treewidth).
(b) Random forests of triangle copies in the Reiher-Rodl sense (each new triangle meets the previous union in <=1 vertex
    or exactly in an edge of an earlier triangle): every induced subgraph on <=8 vertices is K4-minor-free."""
import subprocess, itertools, random
def parse_g6(s):
    s=s.strip(); n=ord(s[0])-63; bits=[]
    for ch in s[1:]:
        v=ord(ch)-63; bits+= [(v>>(5-i))&1 for i in range(6)]
    adj=[set() for _ in range(n)]; k=0
    for j in range(1,n):
        for i in range(j):
            if bits[k]: adj[i].add(j); adj[j].add(i)
            k+=1
    return n,adj
def connected(S,adj):
    S=set(S); 
    if not S: return False
    st=[next(iter(S))]; seen={st[0]}
    while st:
        u=st.pop()
        for w in adj[u]:
            if w in S and w not in seen: seen.add(w); st.append(w)
    return seen==S
def has_k4_minor(n,adj):
    # assign each vertex a label in {0,1,2,3,None}; branch sets connected, nonempty, pairwise adjacent
    for lab in itertools.product(range(5),repeat=n):
        if lab[0]==4 and False: pass
        sets=[[v for v in range(n) if lab[v]==c] for c in range(4)]
        if any(not s for s in sets): continue
        if sets[0][0]>sets[1][0] or sets[1][0]>sets[2][0] or sets[2][0]>sets[3][0]: continue
        if not all(connected(s,adj) for s in sets): continue
        if all(any(w in adj[u] for u in sets[a] for w in sets[b]) for a in range(4) for b in range(a+1,4)): return True
    return False
def tw_le2(n,adj):
    from functools import lru_cache
    full=(1<<n)-1
    def Q(S,v):
        # vertices outside S+{v} reachable from v via paths whose interior is in S
        seen={v}; st=[v]; out=set()
        while st:
            u=st.pop()
            for w in adj[u]:
                if w in seen: continue
                seen.add(w)
                if (S>>w)&1: st.append(w)
                else: out.add(w)
        return len(out)
    @lru_cache(None)
    def ok(S):
        if S==full: return True
        return any(not (S>>v)&1 and Q(S,v)<=2 and ok(S|(1<<v)) for v in range(n))
    return ok(0)
tot=0; k4=0
for n in range(3,8):
    out=subprocess.run(['nauty-geng','-q',str(n)],capture_output=True,text=True).stdout.split()
    for g in out:
        nn,adj=parse_g6(g); a=has_k4_minor(nn,adj); b=not tw_le2(nn,adj)
        assert a==b, g
        tot+=1; k4+=a
    print(f"n={n}: {len(out)} graphs, K4-minor <=> tw>2 holds")
print(f"total {tot} graphs, {k4} with a K4 minor")
random.seed(3); bad=0
for t in range(300):
    edges=set(); V=3; tris=[(0,1,2)]; E=[(0,1),(0,2),(1,2)]
    for _ in range(random.randint(1,12)):
        mode=random.random()
        if mode<0.5: a,b=random.choice(E); c=V; V+=1; tris.append((a,b,c)); E+= [(a,c),(b,c)]
        elif mode<0.8: a=random.randrange(V); tris.append((a,V,V+1)); E+=[(a,V),(a,V+1),(V,V+1)]; V+=2
        else: tris.append((V,V+1,V+2)); E+=[(V,V+1),(V,V+2),(V+1,V+2)]; V+=3
    adj=[set() for _ in range(V)]
    for a,b in E: adj[a].add(b); adj[b].add(a)
    for _ in range(5):
        W=random.sample(range(V),min(V,8)); idx={w:i for i,w in enumerate(W)}
        sub=[set(idx[x] for x in adj[w] if x in idx) for w in W]
        if not tw_le2(len(W),sub): bad+=1
print(f"forests of triangle copies: 1500 induced subgraphs on <=8 vertices, {bad} with treewidth > 2")
