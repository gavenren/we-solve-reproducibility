# All graphs on n <= N vertices (nauty geng): for even-hole-free ones check
#  (i) a bisimplicial vertex exists (Chudnovsky-Seymour, arXiv 1909.10967), (ii) chi <= 2*omega - 1 (Hoang's conjecture).
import subprocess, sys, itertools
from collections import Counter
def graphs(n):
    out = subprocess.run(['nauty-geng', '-q', str(n)], capture_output=True, text=True).stdout.split()
    for s in out:
        # graph6 decode
        data = [ord(c) - 63 for c in s]; N = data[0]; bits = []
        for x in data[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
        adj = [0]*N; k = 0
        for j in range(1, N):
            for i in range(j):
                if bits[k]: adj[i] |= 1 << j; adj[j] |= 1 << i
                k += 1
        yield N, adj
def popcount(x): return bin(x).count('1')
def has_even_hole(N, adj):
    for size in range(4, N + 1, 2):
        for S in itertools.combinations(range(N), size):
            m = 0
            for v in S: m |= 1 << v
            if all(popcount(adj[v] & m) == 2 for v in S):
                # connected 2-regular => a single cycle
                seen = 1 << S[0]; frontier = seen
                while frontier:
                    nb = 0; f = frontier
                    while f:
                        b = f & -f; nb |= adj[b.bit_length() - 1] & m; f ^= b
                    frontier = nb & ~seen; seen |= nb
                if seen == m: return True
    return False
def is_clique(adj, m):
    f = m
    while f:
        b = f & -f; v = b.bit_length() - 1
        if (m & ~b) & ~adj[v]: return False
        f ^= b
    return True
def omega(N, adj):
    best = 0
    for m in range(1, 1 << N):
        c = popcount(m)
        if c > best and is_clique(adj, m): best = c
    return best
def chi(N, adj):
    for k in range(1, N + 1):
        col = [-1]*N
        def bt(v):
            if v == N: return True
            for c in range(k):
                if all(col[u] != c for u in range(N) if adj[v] >> u & 1):
                    col[v] = c
                    if bt(v + 1): return True
            col[v] = -1; return False
        if bt(0): return k
def bisimplicial(N, adj, v):
    nb = [u for u in range(N) if adj[v] >> u & 1]
    # complement of G[N(v)] must be bipartite
    col = {}
    for s in nb:
        if s in col: continue
        col[s] = 0; st = [s]
        while st:
            x = st.pop()
            for y in nb:
                if y != x and not (adj[x] >> y & 1):
                    if y not in col: col[y] = 1 - col[x]; st.append(y)
                    elif col[y] == col[x]: return False
    return True
Nmax = int(sys.argv[1]); stats = Counter(); fails = []
for n in range(1, Nmax + 1):
    for N, adj in graphs(n):
        stats['graphs', n] += 1
        if has_even_hole(N, adj): continue
        stats['ehf', n] += 1
        if not any(bisimplicial(N, adj, v) for v in range(N)): fails.append(('no bisimplicial', n, adj))
        w = omega(N, adj); c = chi(N, adj)
        if c > 2*w - 1: fails.append(('chi > 2w-1', n, adj))
        if c == 2*w - 1 and w >= 2: stats['tight', n, w] += 1
for n in range(1, Nmax + 1):
    print(f"n={n}: {stats['graphs', n]} graphs, {stats['ehf', n]} even-hole-free; tight cases chi=2w-1 (w>=2): " +
          str({w: stats['tight', n, w] for w in range(2, 6) if stats['tight', n, w]}))
print("failures:", len(fails), fails[:3])
# negative control: the 3-cube (it has even holes) has no bisimplicial vertex, so the test can fail
Q3 = [0]*8
for v in range(8):
    for b in range(3): Q3[v] |= 1 << (v ^ (1 << b))
print("control: 3-cube has an even hole:", has_even_hole(8, Q3), "| has a bisimplicial vertex:", any(bisimplicial(8, Q3, v) for v in range(8)))
