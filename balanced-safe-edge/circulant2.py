# Larger cases of the circulant check (hole-length DFS; balanced <=> bipartite and every hole length = 0 mod 4)
from circulant import build, holes
from check import delete
import time
for k, m in [(2, 3), (3, 2), (5, 2)]:
    t = time.time(); N, adj = build(k, m); hl = holes(N, adj, N)
    E = [(u, v) for u in range(N) for v in range(u + 1, N) if adj[u] >> v & 1]
    # by vertex-transitivity (rotation i -> i+1) it suffices to delete edges at vertex 0
    E0 = [e for e in E if 0 in e]
    safe = all(all(L % 4 == 0 for L in holes(N, delete(adj, u, v), N)) for u, v in E0)
    print(f"G({k},{m}), N={N}: hole lengths {sorted(hl)}; G-e balanced for all edges at vertex 0 (all edges up to rotation): {safe}  [{time.time()-t:.0f}s]", flush=True)
