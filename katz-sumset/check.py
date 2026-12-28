# Katz question (record's f_nat reading): brute-force sanity checks over all subsets of {0..M} (Z).
#  (1) every X with |X| >= 2 has |2X| >= 2|X| - 1, so |2X| < k|X| with k <= 3/2 forces |X| = 1;
#  (2) two-element X: |nX| = n + 1;
#  (3) cap: for every A and r < |A|, some proper A' with |A'| >= r has |nA'|/|A'| <= C(n+r-1, r-1)/r.
import itertools
from math import comb
def nfold(X, n):
    S = {0}
    for _ in range(n): S = {s + x for s in S for x in X}
    return S
M = 9; bad = 0; cnt = 0
for size in range(2, 7):
    for X in itertools.combinations(range(M + 1), size):
        cnt += 1
        if len(nfold(X, 2)) < 2 * size - 1: bad += 1
print(f"(1) subsets of {{0..{M}}} of size 2..6: {cnt}; violations of |2X| >= 2|X|-1: {bad}")
print("(2) |nX| for X = {0,1}, n = 1..8:", [len(nfold((0, 1), n)) for n in range(1, 9)], "| X = {0,5}:", [len(nfold((0, 5), n)) for n in range(1, 9)])
bad = 0; cnt = 0
for size in range(2, 6):
    for A in itertools.combinations(range(M + 1), size):
        for n in range(1, 5):
            for r in range(1, size):
                cnt += 1
                best = min(len(nfold(Ap, n)) / len(Ap) for k in range(r, size) for Ap in itertools.combinations(A, k))
                if best > comb(n + r - 1, r - 1) / r + 1e-12: bad += 1
print(f"(3) (A, n, r) triples checked: {cnt}; cap violations: {bad}")
