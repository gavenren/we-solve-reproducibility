"""Elementary checks for Liu-Shi, arXiv:2612.18051, Theorem 1.1(2),(3):
gamma_n = D7^{12n} D6^{-18n} rho7 in B_7, with rho_j = s1...s_{j-1}, D_j = rho_j^j (full twist on the first j strands).
Checks: closure is a knot (permutation is a 7-cycle); exponent sum and sl = e - 7 = -36n-1;
and a brute-force confirmation of the counting lemma behind 'quasipositive knot braid => sl >= -1':
a product of k conjugates of positive generators has exponent sum k, and its permutation is a product of k transpositions,
which can be a single n-cycle only if k >= n-1 (checked exhaustively for n <= 6, k < n-1)."""
from itertools import product, combinations
def rho(j): return list(range(1, j))          # generator indices s1..s_{j-1}
def D(j): return rho(j) * j
def perm_of(word, n):
    p = list(range(n))
    for g in word:
        i = abs(g) - 1
        p[i], p[i+1] = p[i+1], p[i]
    return p
def cycles(p):
    seen, cs = set(), []
    for i in range(len(p)):
        if i in seen: continue
        c, j = 0, i
        while j not in seen: seen.add(j); j = p[j]; c += 1
        cs.append(c)
    return sorted(cs)
for n in range(1, 6):
    word = D(7) * (12*n) + [-g for g in D(6)] * (18*n) + rho(7)
    e = sum(1 if g > 0 else -1 for g in word)
    print(f"n={n}: exponent sum {e} (expected {-36*n+6}), sl = e-7 = {e-7} (expected {-36*n-1}), "
          f"cycle type of permutation {cycles(perm_of(word, 7))}")
# counting lemma: k transpositions never give an n-cycle if k < n-1
ok = True
for n in range(2, 7):
    trans = list(combinations(range(n), 2))
    for k in range(0, n-1):
        for ts in product(trans, repeat=k):
            p = list(range(n))
            for a, b in ts: p[a], p[b] = p[b], p[a]
            if cycles(p) == [n]: ok = False
print("no n-cycle from fewer than n-1 transpositions (n<=6):", ok)
