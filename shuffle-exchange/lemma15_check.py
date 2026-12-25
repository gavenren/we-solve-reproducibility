"""Cross-check Lemma 15 (route formulation) against the group definition for k=2, n=3.

Computes (sigma G)^d directly as a set of permutations of A^3 (right action,
x(ab) = (xa)b) and compares with SAT routability for every permutation, d=3,4,5.
"""
import itertools
from check import routable
k = 2
W = list(itertools.product(range(k), repeat=3)); idx = {w: i for i, w in enumerate(W)}
sigma = tuple(idx[(w[1], w[2], w[0])] for w in W)
G = []
for fib in itertools.product(list(itertools.permutations(range(k))), repeat=k * k):
    img = []
    for w in W:
        f = fib[w[0] * k + w[1]]
        img.append(idx[(w[0], w[1], f[w[2]])])
    G.append(tuple(img))
def comp(p, q):  # x(pq) = (xp)q
    return tuple(q[p[i]] for i in range(len(p)))
SG = {comp(sigma, g) for g in G}
cur = set(SG)
for d in range(1, 6):
    if d > 1: cur = {comp(p, s) for p in cur for s in SG}
    if d >= 3:
        sat = {p for p in itertools.permutations(range(len(W)))
               if routable({W[i]: W[p[i]] for i in range(len(W))}, k, d)}
        print(f"d={d}: |(sigma G)^d|={len(cur)}, routable={len(sat)}, equal={cur == sat}")
