# Sullivan survey Conjecture 6.25 counterexample family T_{m,q}: transitive tournament on 1..m (i -> j for i < j),
# remove 1 -> m, add a path m -> x_1 -> ... -> x_{q-1} -> 1 (q arcs). Exact checks of the record's formulas:
#   P = prod (1 + 1/d+(v)) = 2^q (m-1)^2/(m-2), cycle lengths = {q+2, ..., N}, N = m+q-1,
# and of the two-threshold criterion: integer r is a counterexample iff  P^(1/N) >= 1 + 1/r  and  girth > ceil(N/r).
from fractions import Fraction as F
from math import ceil
import itertools
def build(m, q):
    arcs = [(i, j) for i in range(m) for j in range(i + 1, m) if not (i == 0 and j == m - 1)]
    path = [m - 1] + [m + t for t in range(q - 1)] + [0]
    arcs += list(zip(path, path[1:]))
    return m + q - 1, arcs
def cycle_lengths(n, arcs):
    out = [[] for _ in range(n)]
    for a, b in arcs: out[a].append(b)
    L = set()
    def dfs(s, v, seen, k):
        for w in out[v]:
            if w == s: L.add(k + 1)
            elif w > s and w not in seen: seen.add(w); dfs(s, w, seen, k + 1); seen.discard(w)
    for s in range(n): dfs(s, s, {s}, 0)
    return L
def P(n, arcs):
    d = [0]*n
    for a, b in arcs: d[a] += 1
    assert min(d) > 0
    r = F(1)
    for x in d: r *= 1 + F(1, x)
    return r
bad = 0; nchk = 0
for m in range(3, 11):
    for q in range(2, 8):
        n, arcs = build(m, q); nchk += 1
        p = P(n, arcs); want = F(2**q * (m - 1)**2, m - 2)
        cl = cycle_lengths(n, arcs)
        ok = p == want and cl == set(range(q + 2, n + 1))
        bad += not ok
        # criterion: for r in 1..3n, hypothesis  P >= (1+1/r)^n  (exact rational), conclusion fails iff q+2 > ceil(n/r)
        for r in range(1, 3 * n + 1):
            hyp = p >= (1 + F(1, r)) ** n
            fail = hyp and (q + 2 > ceil(n / r))
            # record's criterion: r >= max(ceil(N/(q+1)), ceil(1/(P^(1/N)-1)))
            t2 = ceil(1 / (float(p) ** (1 / n) - 1))
            crit = r >= max(ceil(n / (q + 1)), t2)
            if fail != crit:
                # float threshold could be off at exact boundary; report
                bad += 1; print("criterion mismatch", m, q, r, fail, crit)
print(f"{nchk} (m,q) pairs, m=3..10, q=2..7: formula/spectrum/criterion mismatches = {bad}")
n, arcs = build(5, 2)
print("source example (m=n-1, q=2), n=6: P =", P(n, arcs), "= 4(n-2)^2/(n-3) =", F(4 * 16, 3), "; cycle lengths", sorted(cycle_lengths(n, arcs)))
# source example (q = 2, N = n): record says it refutes the implication exactly for integer r >= ceil(n/3)
bad = 0
for n in range(4, 201):
    p = F(4 * (n - 2)**2, n - 3)
    fails = [r for r in range(1, 3 * n) if p >= (1 + F(1, r))**n and 4 > ceil(n / r)]
    if fails != list(range(ceil(n / 3), 3 * n)): bad += 1
print("source example, n = 4..200: 'fails exactly for r >= ceil(n/3)' mismatches =", bad)
