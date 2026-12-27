"""Checks for Chang-Cheng-Wang-Wei, arXiv:2612.22664 (Mader's subdivision conjecture).
1. Exact arithmetic for the parameter choices in Section 4.
2. Brute-force: the doubled K_{d,d} of Section 5 has no TT_k subdivision (k=5,6),
   while the doubled K_{d+1,d+1} has one.
3. Random tests of Lemma 2.1 (total cost < 1/2 => a system of disjoint representatives).
"""
from fractions import Fraction as Fr
from itertools import permutations, combinations, product
import random, math, sys

# ---------- 1. constants ----------
alpha_k3 = Fr(49, 750)        # alpha = 49/(750 k^3)
eta_k2 = Fr(14, 75)           # eta = 14/(75 k^2), so k*sqrt(eta) = sqrt(14/75)
lam_k = Fr(9, 8); beta = Fr(7, 10)
assert eta_k2 < Fr(191, 441) ** 2                       # k sqrt(eta) < 191/441
# alpha (1 - k sqrt eta) * 27 k^4 >= k  <=>  27*49/750 * (1 - sqrt(14/75)) >= 1
lhs_lower = 27 * alpha_k3 * (1 - Fr(191, 441))
assert lhs_lower >= 1, lhs_lower
# p*(root) >= beta*eta/(2 alpha) = k
assert beta * eta_k2 / (2 * alpha_k3) == 1
# lambda eta^2/(2 alpha) = 3/10 = 1 - beta (the loss in the marking step)
assert lam_k * eta_k2 ** 2 / (2 * alpha_k3) == 1 - beta
print("constants: lower bound for alpha*(1-k*sqrt(eta))*27k^4/k =", lhs_lower, "(>= 1); p*(root)/k = 1",
      "; lambda*eta^2/(2alpha) =", float(lam_k * eta_k2 ** 2 / (2 * alpha_k3)))

# ---------- 2. lower-bound construction ----------
def doubled_bipartite(d):
    V = list(range(2 * d))
    adj = {v: [w for w in V if (v < d) != (w < d)] for v in V}
    return V, adj

def has_tt(V, adj, k):
    """Exact search for a TT_k subdivision (branch vertices ordered b_0..b_{k-1})."""
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    def paths(b, used, a, z):
        # all simple paths a->z whose internal vertices avoid `used`
        out = []
        stack = [(a, [a])]
        while stack:
            x, p = stack.pop()
            for y in adj[x]:
                if y == z:
                    out.append(p[1:]); continue
                if y in used or y in p:
                    continue
                stack.append((y, p + [y]))
        return out
    def route(b, used, idx):
        if idx == len(pairs):
            return True
        i, j = pairs[idx]
        for inner in sorted(paths(b, used, b[i], b[j]), key=len):
            if route(b, used | set(inner), idx + 1):
                return True
        return False
    seen = set()
    for S in combinations(V, k):
        for b in permutations(S):
            if route(b, set(b), 0):
                return b
    return None

for k in (5, 6):
    a = math.ceil(k / 2)
    d = a * (a - 1) // 2 + k // 2 - 1
    V, adj = doubled_bipartite(d)
    r = has_tt(V, adj, k)
    assert r is None
    V2, adj2 = doubled_bipartite(d + 1)
    r2 = has_tt(V2, adj2, k)
    print(f"k={k}: doubled K_{d},{d} (min outdegree {d}) has no TT_{k} subdivision;",
          f"doubled K_{d+1},{d+1} has one: {r2 is not None}")

# ---------- 3. Lemma 2.1 ----------
def cost(F):
    return Fr(sum(len(A & B) for A in F for B in F), len(F) ** 2)

random.seed(1)
tested = 0
while tested < 3000:
    n = random.randint(4, 9); r = random.randint(2, 4)
    fams = []
    for _ in range(r):
        size = random.randint(1, 4)
        fams.append([frozenset(random.sample(range(n), random.randint(0, 2))) for _ in range(size)])
    tot = sum(cost(F) for F in fams)
    if tot >= Fr(1, 2):
        continue
    ok = any(all(not (c[i] & c[j]) for i in range(r) for j in range(i + 1, r)) for c in product(*fams))
    assert ok, fams
    tested += 1
print("Lemma 2.1: 3000 random instances with total cost < 1/2, all have disjoint representatives")
