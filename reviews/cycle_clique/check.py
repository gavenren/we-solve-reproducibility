"""SAT check of small cycle-clique Ramsey numbers R(C_m, K_n) (review of con_a1bba0ea on
prb_6549f2ad).  R(C_m,K_n) = least N such that every graph on N vertices has a C_m (as a subgraph)
or an independent set of size n.  For each (m, n) we check: SAT on N-1 vertices (a C_m-free graph
with independence number < n exists) and UNSAT on N vertices, with N = (m-1)(n-1)+1, and the
exception R(C_3,K_3) = 6 (the formula would give 5)."""
import itertools, sys, time
from pysat.solvers import Cadical153

def var(i, j, n): return i*n + j + 1 if i < j else j*n + i + 1
def ramsey_sat(m, k, N):
    cl = []
    # no m-cycle: for each cyclic sequence (canonical: min vertex first, second < last)
    for S in itertools.combinations(range(N), m):
        first = S[0]
        for perm in itertools.permutations(S[1:]):
            if perm[0] > perm[-1]: continue
            cyc = (first,) + perm
            cl.append([-var(cyc[i], cyc[(i+1) % m], N) for i in range(m)])
    for S in itertools.combinations(range(N), k):
        cl.append([var(a, b, N) for a, b in itertools.combinations(S, 2)])
    with Cadical153(bootstrap_with=cl) as s:
        return s.solve()
cases = [(3, 3, 6), (4, 3, 7), (5, 3, 9), (6, 3, 11), (7, 3, 13), (4, 4, 10)]
for (m, k, N) in cases:
    t = time.time()
    lo = ramsey_sat(m, k, N - 1); hi = ramsey_sat(m, k, N)
    assert lo and not hi, (m, k, N, lo, hi)
    f = (m-1)*(k-1) + 1
    print(f"R(C_{m},K_{k}) = {N}  (formula (m-1)(n-1)+1 = {f}{', exception' if f != N else ''})"
          f"  [{time.time()-t:.1f}s]", flush=True)
