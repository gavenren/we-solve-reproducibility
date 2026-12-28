# Record's circulant family G(k,m) on Z_N, N = 4km, i ~ j iff i - j = +-1 mod 4m.
# Claims: balanced; holes only of lengths 4 and 4m; every cycle of length 2 mod 4 has >= 2 chords; G - e balanced for all e.
# Hole lengths are found exactly by DFS over induced paths (feasible for small N).
import sys
from check import balanced, delete
def build(k, m):
    N = 4 * k * m; adj = [0]*N
    for i in range(N):
        for j in range(N):
            if i != j and ((i - j) % (4 * m) in (1, 4 * m - 1)): adj[i] |= 1 << j
    return N, adj
def holes(N, adj, maxlen):
    # all induced cycle lengths >= 4 via DFS of induced paths from the minimum vertex
    found = set()
    def dfs(start, path, pmask, last):
        for w in range(start + 1, N):
            if not adj[last] >> w & 1 or pmask >> w & 1: continue
            # w must not be adjacent to interior path vertices (except last), may be adjacent to start (closes)
            inner = pmask & ~(1 << last) & ~(1 << start)
            if adj[w] & inner: continue
            if adj[w] >> start & 1:
                if len(path) + 1 >= 4: found.add(len(path) + 1)
                continue
            if len(path) + 1 < maxlen: dfs(start, path + [w], pmask | 1 << w, w)
    for s in range(N):
        for w in range(s + 1, N):
            if adj[s] >> w & 1: dfs(s, [s, w], (1 << s) | (1 << w), w)
    return found
if __name__ == "__main__":
  for k, m in [(1, 1), (1, 2), (2, 1), (2, 2), (3, 1), (1, 3), (3, 2), (2, 3)]:
      N, adj = build(k, m)
      hl = holes(N, adj, N)
      bal = balanced(N, adj) if N <= 16 else (all(L % 4 == 0 for L in hl))
      allsafe = all(all(L % 4 == 0 for L in holes(N, delete(adj, u, v), N)) for u in range(N) for v in range(u + 1, N) if adj[u] >> v & 1) if N <= 16 else None
      print(f"G({k},{m}), N={N}: degree {bin(adj[0]).count('1')}; hole lengths {sorted(hl)}; balanced {bal}; every G-e balanced: {allsafe}", flush=True)
