# Tao asymmetric-Freiman record: verify the no-carry counts for B = {0,1,N,...,N^{r-1}}, A = kB (iterated sumset):
# |B| = r+1, |A| = C(k+r,r), |A+B| = C(k+r+1,r), |hB| = C(h+r,r); and the GAP bound |hP| <= h^d |P| on random GAPs.
import itertools, random
from math import comb
def sumset(X, Y): return {x + y for x in X for y in Y}
bad = 0; rows = 0
for r in range(1, 5):
    for k in range(1, 6):
        N = 50
        B = {0} | {N ** i for i in range(r)}; A = {0}
        for _ in range(k): A = sumset(A, B)
        AB = sumset(A, B); hB = {0}
        rows += 1
        ok = len(B) == r + 1 and len(A) == comb(k + r, r) and len(AB) == comb(k + r + 1, r)
        for h in range(1, 7):
            hB = sumset(hB, B); ok &= len(hB) == comb(h + r, r)
        bad += not ok
print(f"no-carry counts, r=1..4, k=1..5, h<=6, N=50: {rows} cases, mismatches {bad}")
random.seed(0); bad = 0
for _ in range(3000):
    d = random.randint(1, 3); a0 = random.randint(-20, 20); gens = [random.randint(-30, 30) for _ in range(d)]; L = [random.randint(1, 5) for _ in range(d)]
    P = {a0 + sum(u * g for u, g in zip(us, gens)) for us in itertools.product(*[range(l) for l in L])}
    hP = {0}
    for h in range(1, 5):
        hP = sumset(hP, P); bad += len(hP) > h ** d * len(P)
print("random GAPs (rank<=3, possibly non-proper), |hP| <= h^d |P| for h<=4: violations", bad)
# explicit witness parameters for K = 2, d = 1, C = 10: need r > d, 1 + r/(k+1) < K, C(h+r,r) > C h^d C(k+r,r)
K, d, C = 2, 1, 10; r = d + 1; k = 2
while not 1 + r / (k + 1) < K: k += 1
h = 1
while not comb(h + r, r) > C * h ** d * comb(k + r, r): h += 1
print(f"witness for K={K}, d={d}, C={C}: r={r}, k={k}, h={h}, |B|={r+1}, |A|={comb(k+r,r)}, |A+B|/|A|={comb(k+r+1,r)/comb(k+r,r):.3f}")
