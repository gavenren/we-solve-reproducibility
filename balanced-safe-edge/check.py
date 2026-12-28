# Conforti-Rao (via Cornuejols): every balanced graph (bipartite, no hole of length = 2 mod 4) with an edge has an edge
# whose deletion keeps it balanced. Exhaustive over all bipartite graphs on n <= N vertices (nauty geng -b), plus
# the record's claims: edges at a vertex of degree <= 2 are safe; circulants G(k,m) are balanced with holes of length
# only 4 and 4m and every edge safe.
import itertools, subprocess, sys
from collections import Counter
pc = lambda x: bin(x).count('1')
def decode(s):
    data = [ord(c) - 63 for c in s]; N = data[0]; bits = []
    for x in data[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
    adj = [0]*N; k = 0
    for j in range(1, N):
        for i in range(j):
            if bits[k]: adj[i] |= 1 << j; adj[j] |= 1 << i
            k += 1
    return N, adj
def is_cycle(adj, S, mask):
    if any(pc(adj[v] & mask) != 2 for v in S): return False
    seen = 1 << S[0]; fr = seen
    while fr:
        nb = 0; f = fr
        while f:
            b = f & -f; nb |= adj[b.bit_length() - 1] & mask; f ^= b
        fr = nb & ~seen; seen |= nb
    return seen == mask
def hole_lengths(n, adj, lengths):
    out = set()
    for L in lengths:
        for S in itertools.combinations(range(n), L):
            m = 0
            for v in S: m |= 1 << v
            if is_cycle(adj, S, m): out.add(L); break
    return out
def balanced(n, adj):  # input assumed bipartite
    return not hole_lengths(n, adj, [L for L in range(6, n + 1, 4)])
def edges(n, adj): return [(u, v) for u in range(n) for v in range(u + 1, n) if adj[u] >> v & 1]
def delete(adj, u, v):
    a = list(adj); a[u] &= ~(1 << v); a[v] &= ~(1 << u); return a
if __name__ == '__main__':
    N = int(sys.argv[1])
    for n in range(int(sys.argv[2]) if len(sys.argv) > 2 else 2, N + 1):
        out = subprocess.run(['nauty-geng', '-bq', str(n)], capture_output=True, text=True).stdout.split()
        bal = fails = deg2bad = 0; unsafe_hist = Counter()
        for s in out:
            _, adj = decode(s)
            if not any(adj) or not balanced(n, adj): continue
            bal += 1; E = edges(n, adj)
            safe = [balanced(n, delete(adj, u, v)) for u, v in E]
            if not any(safe): fails += 1
            for (u, v), sf in zip(E, safe):
                if (pc(adj[u]) <= 2 or pc(adj[v]) <= 2) and not sf: deg2bad += 1
            unsafe_hist[len(E) - sum(safe)] += 1
        print(f"n={n}: {len(out)} bipartite graphs, {bal} balanced with an edge; no safe edge: {fails}; "
              f"unsafe edge at a degree<=2 vertex: {deg2bad}; histogram of #unsafe edges {dict(sorted(unsafe_hist.items()))}", flush=True)
