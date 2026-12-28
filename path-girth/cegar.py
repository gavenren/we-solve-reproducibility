# Search for oriented graphs with directed girth >= G, min outdegree >= d and longest path < (G-1)d arcs
# (counterexamples to Thomasse's path conjecture; G = 3 is the 2d-path conjecture), by SAT + lazy path blocking. Usage: cegar.py n d G
import sys, itertools, time
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
n, d = int(sys.argv[1]), int(sys.argv[2]); G = int(sys.argv[3]); L = (G - 1) * d   # want longest path <= L-1 arcs, i.e. no path on L+1 vertices
pool = IDPool(); x = {(u, v): pool.id(('x', u, v)) for u in range(n) for v in range(n) if u != v}
cl = []
for u, v in itertools.combinations(range(n), 2): cl.append([-x[u, v], -x[v, u]])
for u, v, w in (itertools.permutations(range(n), 3) if G >= 4 else []):
    if u < v and u < w: cl.append([-x[u, v], -x[v, w], -x[w, u]])
for u in range(n):
    enc = CardEnc.atleast([x[u, v] for v in range(n) if v != u], bound=d, vpool=pool, encoding=EncType.seqcounter); cl += enc.clauses
# light symmetry breaking: vertex 0 -> 1,2,..,d
for v in range(1, d + 1): cl.append([x[0, v]])
s = Cadical153(bootstrap_with=cl)
def long_path(adj):
    # DP over subsets: best[mask][v] = True if a path visiting mask ends at v; return a path with L+1 vertices if any
    from functools import lru_cache
    par = {}
    frontier = {(1 << v, v) for v in range(n)}
    for k in range(L):
        nf = set()
        for (m, v) in frontier:
            for w in adj[v]:
                if not m >> w & 1:
                    key = (m | 1 << w, w)
                    if key not in par: par[key] = (m, v); nf.add(key)
        frontier = nf
        if not frontier: return None
    m, v = next(iter(frontier)); path = [v]
    while (m, v) in par: m, v = par[m, v]; path.append(v)
    return path[::-1]
it = 0; t0 = time.time()
while s.solve():
    it += 1; model = set(l for l in s.get_model() if l > 0)
    adj = [[v for v in range(n) if v != u and x[u, v] in model] for u in range(n)]
    p = long_path(adj)
    if p is None:
        print(f"FOUND n={n} d={d} after {it} iterations:"); print([(u, v) for u in range(n) for v in adj[u]]); break
    s.add_clause([-x[p[i], p[i + 1]] for i in range(L)])
    if it % 2000 == 0: print(it, round(time.time() - t0), flush=True)
else:
    print(f"UNSAT n={n} d={d} g>={G}: no oriented graph with girth>={G}, delta+>={d}, longest path < {L} arcs ({it} iterations, {time.time()-t0:.0f}s)")
