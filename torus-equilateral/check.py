"""Exact check of the 81-point equilateral set in the 36-dimensional torus (Guo, arXiv:2612.17907, Cor. 1.3).

m = 9. V = one representative from each pair {v, -v} of primitive vectors (a,b) mod 9
(gcd(a,b,9) = 1). |V| = 36. Phi(u,v) = ((a u + b v)/9 mod 1)_{(a,b) in V}.
For every nonzero (u,v) we compute, in exact rational arithmetic,
  d1 = sum rho(.)  and  d2^2 = sum rho(.)^2,  rho(t) = distance from t to Z.
Translation invariance of d_p means a subgroup is equilateral iff all nonzero points have
the same norm; we also check all 81*80/2 pairwise distances directly.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd

m = 9
prim = [(a, b) for a, b in product(range(m), repeat=2) if gcd(gcd(a, b), m) == 1]
V = []
for a, b in prim:
    if ((-a) % m, (-b) % m) not in V:
        V.append((a, b))
print("dimension n =", len(V), "; 2n+1 =", 2*len(V)+1)

def rho(k):  # k is an integer residue mod m; distance of k/m to Z
    k %= m
    return F(min(k, m-k), m)

pts = [tuple((a*u + b*v) % m for a, b in V) for u, v in product(range(m), repeat=2)]
assert len(set(pts)) == m*m, "embedding not injective"
d1s, d2s = set(), set()
for i in range(len(pts)):
    for j in range(i+1, len(pts)):
        diff = [x - y for x, y in zip(pts[i], pts[j])]
        d1s.add(sum(rho(k) for k in diff))
        d2s.add(sum(rho(k)**2 for k in diff))
print("points:", len(pts))
print("distinct d1 distances:", d1s, " expected n/4 =", F(len(V), 4))
print("distinct d2^2 distances:", d2s, " expected n/12 =", F(len(V), 12))
