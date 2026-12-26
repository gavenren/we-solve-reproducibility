"""Checks for the review of the OpenAI claim summary on random k-SAT threshold
existence, via D. Gamarnik's exposition arXiv:2611.10139v1.

Model inside the proof (Sec. 3.1): each clause picks k literals independently
and uniformly from the 2n literals (with replacement).

1. Exact: for any satisfiable phi with f frozen variables, the number of
   k-tuples of literals C with phi & C unsatisfiable is exactly f^k
   (so P = (f/2n)^k, used in Lemmas 3.1, 3.4 and Theorem 3.7).
2. Exact: the convexity step (9)-(10) of Theorem 3.7 for every split n1+n2=n.
3. Monte Carlo: Lemma 3.1, P(phi & C0 sat) >= P(phi & C1..CR sat) - n^{-(k-1)/k}
   with R = ceil(2 n^{1/k}), for random phi near the threshold.
4. Simulation (sanity only): hitting time H_n for k=3 in the standard model
   (distinct variables), median/n and Var/n for n = 50, 100, 200.
"""
import itertools, math, random, statistics, sys
from pysat.solvers import Cadical153

rng = random.Random(20261226)

def rand_clause_wr(n, k):
    return [rng.choice([1, -1]) * rng.randrange(1, n + 1) for _ in range(k)]

def rand_clause_std(n, k):
    vs = rng.sample(range(1, n + 1), k)
    return [v * rng.choice([1, -1]) for v in vs]

def solutions(n, clauses):
    sols = []
    for bits in range(1 << n):
        ok = True
        for c in clauses:
            if not any(((bits >> (abs(l) - 1)) & 1) == (l > 0) for l in c):
                ok = False
                break
        if ok:
            sols.append(bits)
    return sols

def false_literals(n, sols):
    """literals that are false in every solution"""
    out = []
    for v in range(1, n + 1):
        vals = {(s >> (v - 1)) & 1 for s in sols}
        if vals == {1}:
            out.append(-v)
        elif vals == {0}:
            out.append(v)
    return out

# ---- 1 and 2
k = 3
n = 9
lits = [s * v for v in range(1, n + 1) for s in (1, -1)]
tested = 0
for trial in range(300):
    m = rng.randrange(10, 45)
    phi = [rand_clause_wr(n, k) for _ in range(m)]
    sols = solutions(n, phi)
    if not sols:
        continue
    fl = false_literals(n, sols)
    f = len(fl)
    sset = set(sols)
    cnt = 0
    for C in itertools.product(lits, repeat=k):
        if not any(any(((s >> (abs(l) - 1)) & 1) == (l > 0) for l in C) for s in sols):
            cnt += 1
    assert cnt == f ** k, (cnt, f)
    for n1 in range(1, n):
        n2 = n - n1
        f1 = sum(1 for l in fl if abs(l) <= n1)
        f2 = f - f1
        lhs = n1 / n * (f1 / (2 * n1)) ** k + n2 / n * (f2 / (2 * n2)) ** k
        assert lhs >= (f / (2 * n)) ** k - 1e-15
    tested += 1
print(f"1-2: frozen-literal identity and convexity step exact on {tested} satisfiable formulas (n={n}, k=3)")

# ---- 3 Lemma 3.1 (Monte Carlo)
n = 14
worst = -1
for trial in range(40):
    m = rng.randrange(30, 62)
    phi = [rand_clause_wr(n, k) for _ in range(m)]
    sols = solutions(n, phi)
    if not sols:
        continue
    f = len(false_literals(n, sols))
    lhs = 1 - (f / (2 * n)) ** (k - 1)
    R = math.ceil(2 * n ** (1 / k))
    N = 4000
    hit = 0
    for _ in range(N):
        cls = [rand_clause_wr(n, k) for _ in range(R)]
        if any(all(any(((s >> (abs(l) - 1)) & 1) == (l > 0) for l in c) for c in cls) for s in sols):
            hit += 1
    rhs = hit / N - n ** (-(k - 1) / k)
    se = math.sqrt(0.25 / N)
    worst = max(worst, rhs - lhs)
    assert rhs - lhs < 4 * se, (lhs, rhs)
print(f"3: Lemma 3.1 holds on sampled formulas (n=14, max RHS-LHS = {worst:.4f}, MC error ~0.03)")

# ---- 4 hitting-time simulation
def hitting_time(n, k, cap):
    cls = [rand_clause_std(n, k) for _ in range(cap)]
    lo, hi = 0, cap  # sat at lo; find largest m <= cap with first m clauses sat
    with Cadical153(bootstrap_with=cls[:cap]) as s:
        if s.solve():
            return cap
    while hi - lo > 1:
        mid = (lo + hi) // 2
        with Cadical153(bootstrap_with=cls[:mid]) as s:
            if s.solve():
                lo = mid
            else:
                hi = mid
    return lo

samples = int(sys.argv[1]) if len(sys.argv) > 1 else 150
for n in [50, 100, 200]:
    H = [hitting_time(n, 3, 6 * n) for _ in range(samples)]
    print(f"4: k=3 n={n}: median H/n = {statistics.median(H)/n:.3f}, mean H/n = {statistics.mean(H)/n:.3f}, Var(H)/n = {statistics.variance(H)/n:.2f} ({samples} samples)")
