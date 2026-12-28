# l-local "tree of triangles" (record's interpretation): connected graph with an edge, every edge in >= 2 triangles,
# every induced subgraph on <= l vertices a partial 2-tree (= K4-minor-free = treewidth <= 2).
# For l = 3..6, find the least order n (exhaustive via nauty geng -c -d<l>, since delta >= l is the record's necessary bound,
# re-verified here separately for small n without the -d filter).
import subprocess, sys, itertools
def decode(s):
    data = [ord(c) - 63 for c in s]; N = data[0]; bits = []
    for x in data[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
    adj = [set() for _ in range(N)]; k = 0
    for j in range(1, N):
        for i in range(j):
            if bits[k]: adj[i].add(j); adj[j].add(i)
            k += 1
    return N, adj
def tw2(vs, adj):
    # K4-minor-free test by series-parallel reduction on the induced subgraph
    g = {v: set(adj[v]) & vs for v in vs}
    changed = True
    while g and changed:
        changed = False
        for v in list(g):
            if len(g[v]) <= 1:
                for u in g[v]: g[u].discard(v)
                del g[v]; changed = True
            elif len(g[v]) == 2:
                a, b = g[v]
                g[a].discard(v); g[b].discard(v); g[a].add(b); g[b].add(a); del g[v]; changed = True
    return not g
def ok(N, adj, l):
    for u in range(N):
        for v in adj[u]:
            if u < v and len(adj[u] & adj[v]) < 2: return False
    for S in itertools.combinations(range(N), min(l, N)):
        if not tw2(set(S), adj): return False
    return True
l = int(sys.argv[1]); nmax = int(sys.argv[2]); mindeg = sys.argv[3] if len(sys.argv) > 3 else str(l)
for n in range(3, nmax + 1):
    # for l >= 4 a K4 is itself a forbidden 4-vertex induced subgraph, so geng's -k (K4-free) filter is safe
    flags = '-cq' + ('k' if l >= 4 else '')
    proc = subprocess.Popen(['nauty-geng', flags, '-d' + mindeg, str(n)], stdout=subprocess.PIPE, text=True)
    cnt = 0; hits = []
    for line in proc.stdout:
        cnt += 1; s = line.strip()
        if ok(*decode(s), l): hits.append(s)
    print(f"l={l} n={n}: {cnt} connected graphs (geng {flags} -d{mindeg}); valid: {len(hits)} {hits[:3]}", flush=True)
    if hits: break
