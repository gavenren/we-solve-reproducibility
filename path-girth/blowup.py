# Check the record's formula l(B) = s*m + R - 1 for cyclic blow-ups B(a_0..a_{m-1}) (layers L_i -> L_{i+1 mod m}),
# with s = min a_i and R = longest cyclic run of layers of size >= s+1 (R = 0 if all equal), by exact longest-path DP.
import itertools
def longest(sizes):
    m = len(sizes); V = [(i, j) for i in range(m) for j in range(sizes[i])]; idx = {v: k for k, v in enumerate(V)}; n = len(V)
    adj = [[idx[(i + 1) % m, j2] for j2 in range(sizes[(i + 1) % m])] for (i, j) in V]
    best = 0; reach = {(1 << v, v) for v in range(n)}; k = 0
    while reach:
        best = k; nr = set()
        for (mask, v) in reach:
            for w in adj[v]:
                if not mask >> w & 1: nr.add((mask | 1 << w, w))
        reach = nr; k += 1
    return best
def formula(a):
    m = len(a); s = min(a); big = [x >= s + 1 for x in a]
    if not any(big): R = 0
    else:
        R = 0
        for st in range(m):
            r = 0
            while r < m and big[(st + r) % m]: r += 1
            R = max(R, r)
    return s * m + R - 1
bad = tot = 0
for m in range(3, 7):
    for a in itertools.product(range(1, 4), repeat=m):
        if sum(a) > 14: continue
        tot += 1; bad += longest(a) != formula(a)
print(f"cyclic blow-ups m=3..6, layer sizes 1..3, at most 14 vertices: {tot} checked, formula mismatches {bad}")
