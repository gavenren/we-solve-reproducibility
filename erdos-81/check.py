"""Exact small-case check for Erdos #81: over all chordal graphs on n <= 7 vertices
(networkx graph atlas, all graphs up to isomorphism), compute the clique partition
number cp(G) (minimum number of cliques whose edge sets partition E(G)) exactly,
and compare max cp with floor(n(n+1)/6), the value claimed (for large n) by the
2026 proposed solution github.com/N0zoM1z0/erdos-81."""
import networkx as nx
from itertools import combinations
from functools import lru_cache

def cp(G):
    edges = [tuple(sorted(e)) for e in G.edges()]
    idx = {e: i for i, e in enumerate(edges)}
    cl = []
    for C in nx.find_cliques(G):
        for k in range(2, len(C)+1):
            for S in combinations(sorted(C), k):
                m = 0
                for a, b in combinations(S, 2): m |= 1 << idx[(a, b)]
                cl.append(m)
    cl = list(set(cl))
    full = (1 << len(edges)) - 1
    by_edge = [[m for m in cl if m >> i & 1] for i in range(len(edges))]
    best = [len(edges)]
    def rec(cov, used):
        if used >= best[0]: return
        if cov == full: best[0] = used; return
        rem = full & ~cov
        i = (rem & -rem).bit_length() - 1
        # lower bound: remaining edges / max clique edges
        for m in sorted(by_edge[i], key=lambda m: -bin(m).count('1')):
            if m & cov == 0: rec(cov | m, used + 1)
    if not edges: return 0
    rec(0, 0); return best[0]

res = {}
for G in nx.graph_atlas_g():
    n = G.number_of_nodes()
    if n < 1 or not nx.is_chordal(G): continue
    c = cp(G)
    if n not in res or c > res[n][0]: res[n] = (c, sorted(G.edges()))
    res.setdefault(('count', n), 0); res[('count', n)] += 1
ok = True
for n in range(1, 8):
    c, ex = res[n]; bound = n*(n+1)//6
    ok &= c <= bound
    print("n=%d chordal graphs=%d max cp=%d floor(n(n+1)/6)=%d %s extremal example edges=%s" % (n, res[('count', n)], c, bound, "ok" if c <= bound else "EXCEEDS", ex))
print("ALL n<=7 WITHIN BOUND" if ok else "SOME n EXCEEDS (bound claimed only for large n)")

# n = 8, 9: generate chordal graphs by adding a simplicial vertex joined to a clique
# (every chordal graph has a simplicial vertex), deduplicating up to isomorphism.
def extend(graphs):
    out = {}
    for G in graphs:
        n = G.number_of_nodes()
        seen_sets = set()
        for C in nx.find_cliques(G):
            for k in range(0, len(C)+1):
                for S in combinations(sorted(C), k):
                    if S in seen_sets: continue
                    seen_sets.add(S)
                    H = G.copy(); H.add_node(n); H.add_edges_from((n, s) for s in S)
                    h = nx.weisfeiler_lehman_graph_hash(H, iterations=4)
                    bucket = out.setdefault(h, [])
                    if not any(nx.is_isomorphic(H, K) for K in bucket):
                        bucket.append(H)
    return [H for b in out.values() for H in b]

level = [G for G in nx.graph_atlas_g() if G.number_of_nodes() == 7 and nx.is_chordal(G)]
level = [nx.convert_node_labels_to_integers(G) for G in level]
import sys
for n in (8, 9):
    level = extend(level)
    best = max(level, key=cp); c = cp(best); bound = n*(n+1)//6
    print("n=%d chordal graphs=%d max cp=%d floor(n(n+1)/6)=%d %s" % (n, len(level), c, bound, "ok" if c <= bound else "EXCEEDS"), flush=True)
