# Monte Carlo for excursion counts at o in uniform Eulerian circuit of complete digraph D_n.
# BEST: uniform Eulerian circuit from o <-> (uniform spanning arborescence T oriented toward o, for v!=o last exit = T-arc;
# uniformly random order of other out-arcs at each v != o with last-exit arc last; uniform order of all out-arcs at o).
# Then walk. On complete digraph, in-arborescence toward o is a uniform spanning tree of K_n (Wilson / Aldous-Broder).
import random,sys,math
def sample(n,rng):
    # uniform spanning tree of K_n via random Pruefer code, rooted at 0
    if n==2: parent={1:0}
    else:
        pr=[rng.randrange(n) for _ in range(n-2)]
        deg=[1]*n
        for x in pr: deg[x]+=1
        import heapq
        leaves=[i for i in range(n) if deg[i]==1]; heapq.heapify(leaves)
        edges=[]
        for x in pr:
            l=heapq.heappop(leaves); edges.append((l,x)); deg[x]-=1
            if deg[x]==1: heapq.heappush(leaves,x)
        u=heapq.heappop(leaves); w=heapq.heappop(leaves); edges.append((u,w))
        adj=[[] for _ in range(n)]
        for a,b in edges: adj[a].append(b); adj[b].append(a)
        parent={}; st=[0]; seen={0}
        while st:
            a=st.pop()
            for b in adj[a]:
                if b not in seen: seen.add(b); parent[b]=a; st.append(b)
    order=[]
    for v in range(n):
        outs=[w for w in range(n) if w!=v]
        if v==0: rng.shuffle(outs)
        else:
            p=parent[v]; outs.remove(p); rng.shuffle(outs); outs.append(p)
        order.append(outs)
    ptr=[0]*n; v=0; t=0; last=0; exc=[]
    M=n*(n-1)
    while t<M:
        w=order[v][ptr[v]]; ptr[v]+=1; v=w; t+=1
        if v==0: exc.append(t-last); last=t
    assert len(exc)==n-1 and sum(exc)==M
    return exc
if __name__=='__main__':
    n=int(sys.argv[1]); R=int(sys.argv[2]); rng=random.Random(int(sys.argv[3]))
    cnt={}
    for _ in range(R):
        for L in sample(n,rng): cnt[L]=cnt.get(L,0)+1
    import json; json.dump({'n':n,'R':R,'cnt':cnt},open(f'/tmp/rev/eul_{n}_{sys.argv[3]}.json','w'))
