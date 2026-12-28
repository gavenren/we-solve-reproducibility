# Extensions on all graphs with <= N vertices (nauty geng), reusing check.py's helpers:
#  (a) rooted bisimplicial theorem: for every clique K with |K|<=2 (incl. empty) and N[K] != V,
#      some bisimplicial vertex lies outside N[K]   [even-hole-free graphs]
#  (b) d(G) <= 3 (3-divisibility), with d computed exactly        [even-hole-free graphs]
#  (c) d(G) <= ceil(chi/(omega-1)) for every graph with an edge    [all graphs]
#  (d) list version: random lists of 3 colours from a palette of 5; a colouring with no
#      monochromatic maximum clique exists                          [even-hole-free graphs]
import sys, random, itertools
sys.argv = [sys.argv[0], '0'] + sys.argv[1:]
exec(open('check.py').read().split('Nmax = int')[0])
N = int(sys.argv[2]); random.seed(1)
def max_cliques(n, adj, w):
    return [S for S in itertools.combinations(range(n), w) if all(adj[a] >> b & 1 for a, b in itertools.combinations(S, 2))]
def has_good(n, cl, lists):
    # backtracking: assign colours from lists so no clique in cl is monochromatic
    col = [None]*n; by_last = [[] for _ in range(n)]
    for S in cl: by_last[max(S)].append(S)
    def bt(v):
        if v == n: return True
        for c in lists[v]:
            col[v] = c
            if all(any(col[u] != c for u in S if u != v) for S in by_last[v]) and bt(v + 1): return True
        col[v] = None; return False
    return bt(0)
def d_of(n, cl):
    for k in range(1, n + 1):
        if has_good(n, cl, [range(k)]*n): return k
stats = dict(rooted=0, div=0, transfer=0, lists=0, ehf=0, all=0); fails = []
for n in range(1, N + 1):
    for _, adj in graphs(n):
        if not any(adj): continue
        stats['all'] += 1
        w = omega(n, adj); c = chi(n, adj); cl = max_cliques(n, adj, w); d = d_of(n, cl)
        if d > -(-c // (w - 1)): fails.append(('transfer', adj))
        stats['transfer'] += 1
        if has_even_hole(n, adj): continue
        stats['ehf'] += 1
        bis = [bisimplicial(n, adj, v) for v in range(n)]
        Ks = [()] + [(v,) for v in range(n)] + [(a, b) for a in range(n) for b in range(a + 1, n) if adj[a] >> b & 1]
        for K in Ks:
            NK = set(K)
            for k in K: NK |= {u for u in range(n) if adj[k] >> u & 1}
            if len(NK) == n: continue
            stats['rooted'] += 1
            if not any(bis[v] for v in range(n) if v not in NK): fails.append(('rooted', K, adj))
        if d > 3: fails.append(('div', adj))
        stats['div'] += 1
        for _ in range(20):
            lists = [random.sample(range(5), 3) for _ in range(n)]
            stats['lists'] += 1
            if not has_good(n, cl, lists): fails.append(('list', lists, adj))
print("graphs with an edge, n <=", N, ":", stats['all'], "| even-hole-free:", stats['ehf'])
print("rooted (G,K) instances:", stats['rooted'], "| divisibility checks:", stats['div'], "| transfer checks:", stats['transfer'], "| random list assignments:", stats['lists'])
print("failures:", len(fails), fails[:3])
C5 = [0]*5
for i in range(5): C5[i] |= 1 << ((i + 1) % 5) | 1 << ((i - 1) % 5)
print("sharpness: d(C5) =", d_of(5, max_cliques(5, C5, 2)))
