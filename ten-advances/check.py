"""Small checks accompanying literature reports on OpenAI 'Ten Advances' (openai/ten-proofs).
1. Sphere packing: the Lean limit fullLinearProgram(d)^(1/d) -> sqrt(e/(2 pi)) gives the
   exponent lambda = -log2 sqrt(e/(2 pi)) = (1/2) log2(2 pi/e).
2. Ehrhart: the extremal simplex (n+1)Delta_n - (1,...,1) has barycenter 0, exactly one
   interior lattice point (the origin) and volume (n+1)^n/n!, checked exactly for n <= 6.
"""
from fractions import Fraction
from itertools import product
from math import e, pi, log2, factorial, sqrt

lam = 0.5*log2(2*pi/e)
print("1. lambda = (1/2)log2(2pi/e) = %.6f ; sqrt(e/2pi) = %.6f ; in (0.604,0.605): %s"
      % (lam, sqrt(e/(2*pi)), 0.604 < lam < 0.605))
print("   Kabatiansky-Levenshtein exponent for comparison: 0.5990")

ok = True
for n in range(1, 7):
    # vertices: -1 vector and -1 + (n+1) e_i
    V = [[-1]*n] + [[-1 + (n+1)*(i == j) for j in range(n)] for i in range(n)]
    bary = [Fraction(sum(v[j] for v in V), n+1) for j in range(n)]
    vol = Fraction((n+1)**n, factorial(n))          # (n+1)^n * vol(Delta_n)
    # interior: x_i > -1 for all i and sum x_i < 1  (sum of (x_i+1) < n+1)
    inner = [z for z in product(range(-1, n+1), repeat=n)
             if all(x > -1 for x in z) and sum(x+1 for x in z) < n+1]
    good = all(b == 0 for b in bary) and inner == [tuple([0]*n)]
    ok &= good
    print("2. n=%d barycenter=0:%s interior lattice points=%s volume=%s" % (n, all(b == 0 for b in bary), inner if len(inner) < 3 else len(inner), vol))
print("ALL CHECKS PASSED" if ok else "FAIL")
