# Record's defect identity for balanced oriented graphs with no directed triangle:
#   sum_v (|N2+(v)| - d(v)) = T + 2W - C   (T transitive triangles, W open in-wedges, C = sum over ordered
#   nonadjacent (u,w) of max(p_uw - 1, 0), p_uw = number of 2-paths u -> w).
# Tested on every circulant digraph C_n(S), S subset of {1..n-1}, S cap -S empty, with no directed triangle, n <= 16.
import itertools
def check(n, S):
    A = {(u, (u + s) % n) for u in range(n) for s in S}
    if any((u, v) in A and (v, w) in A and (w, u) in A for (u, v) in A for w in range(n)): return None
    out = {u: {v for (x, v) in A if x == u} for u in range(n)}; inn = {u: {x for (x, v) in A if v == u} for u in range(n)}
    adj = lambda x, y: (x, y) in A or (y, x) in A
    lhs = 0
    for v in range(n):
        two = set().union(*[out[w] for w in out[v]]) - out[v] - {v} if out[v] else set()
        lhs += len(two) - len(out[v])
    T = sum(1 for u in range(n) for v in out[u] for w in out[v] if (u, w) in A)
    W = sum(1 for v in range(n) for x, y in itertools.combinations(sorted(inn[v]), 2) if not adj(x, y))
    C = 0
    for u in range(n):
        for w in range(n):
            if u != w and not adj(u, w):
                p = sum(1 for v in out[u] if (v, w) in A); C += max(p - 1, 0)
    return lhs == T + 2 * W - C
tot = bad = 0
for n in range(3, 17):
    for k in range(1, n):
        for S in itertools.combinations(range(1, n), k):
            if any((n - s) in S for s in S): continue
            r = check(n, S)
            if r is None: continue
            tot += 1; bad += not r
print(f"circulants with no directed triangle, n <= 16: {tot}; identity failures {bad}")
