# Strong B_h power sets (record prb_ceb85657): for small h, d, N compute the exact maximum |S|, S subset [N], such that
# S^(d) = {x^d} has all h-fold multiset sums distinct (= no nontrivial solution under the equality-class convention),
# and compare with the record's bound C(|S|+h-1, h) <= h(N^d - 1) + 1. Also checks the equivalence on random tuples.
import itertools, random
from math import comb
def ok(S, h, d):
    seen = set()
    for c in itertools.combinations_with_replacement(S, h):
        s = sum(x ** d for x in c)
        if s in seen: return False
        seen.add(s)
    return True
def maxset(N, h, d):
    best = []
    def bt(i, S):
        nonlocal best
        if len(S) + (N - i + 1) <= len(best): return
        if len(S) > len(best): best = S[:]
        for x in range(i, N + 1):
            if ok(S + [x], h, d): bt(x + 1, S + [x])
    bt(1, []); return best
for h, d, Ns in [(2, 1, [10, 20, 30]), (2, 2, [10, 20, 30]), (3, 1, [10, 20, 30]), (3, 2, [10, 15, 20]), (2, 3, [10, 20, 30])]:
    for N in Ns:
        S = maxset(N, h, d); s = len(S)
        lhs = comb(s + h - 1, h); rhs = h * (N ** d - 1) + 1
        print(f"h={h} d={d} N={N}: max |S| = {s} (e.g. {S}); C(|S|+h-1,h) = {lhs} <= h(N^d-1)+1 = {rhs}: {lhs <= rhs}; largest s allowed by bound: {max(t for t in range(1, N+1) if comb(t+h-1,h) <= rhs)}", flush=True)
# equivalence: for S with all h-multiset sums of d-th powers distinct, every solution of the 2h-variable equation is
# trivial in the equality-class sense (each value's coefficient sum is 0), and conversely (random tests)
random.seed(1); bad = 0
for _ in range(2000):
    h = random.randint(2, 3); d = random.randint(1, 2); S = random.sample(range(1, 25), random.randint(2, 5))
    strong = ok(S, h, d)
    nontriv = False
    for xs in itertools.product(S, repeat=2 * h):
        if sum(x ** d for x in xs[:h]) == sum(x ** d for x in xs[h:]):
            coef = {}
            for i, x in enumerate(xs): coef[x] = coef.get(x, 0) + (1 if i < h else -1)
            if any(c != 0 for c in coef.values()): nontriv = True; break
    bad += strong == nontriv
print("equivalence check on 2000 random (S,h,d): mismatches", bad)
