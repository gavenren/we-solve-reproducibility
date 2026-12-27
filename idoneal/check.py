"""Idoneal numbers up to N via Euler's criterion: n is idoneal iff n != ab+bc+ca for all 0<a<b<c.
Cross-check for n <= 5000: n is idoneal iff every form class of discriminant -4n has order <= 2,
i.e. the number of reduced primitive forms h(-4n) equals the number of ambiguous reduced forms."""
import numpy as np, sys, math
N = int(sys.argv[1]) if len(sys.argv) > 1 else 10**7
mark = np.zeros(N + 1, dtype=bool)
a = 1
while a * (a + 1) + (2 * a + 1) * (a + 2) <= N:
    b = a + 1
    while a * b + (a + b) * (b + 1) <= N:
        s = a + b
        mark[a * b + s * (b + 1)::s] = True
        b += 1
    a += 1
ido = [n for n in range(1, N + 1) if not mark[n]]
print(f"idoneal n <= {N}: {len(ido)} numbers; largest {ido[-1]}")
print(ido)
EULER = [1,2,3,4,5,6,7,8,9,10,12,13,15,16,18,21,22,24,25,28,30,33,37,40,42,45,48,57,58,60,70,72,78,85,88,93,102,105,112,120,130,133,165,168,177,190,210,232,240,253,273,280,312,330,345,357,385,408,462,520,760,840,1320,1365,1848]
assert ido == EULER, "differs from the Euler-Gauss list"
print("matches the classical list of 65")
# independent cross-check by reduced forms
def classes(n):
    D = -4 * n; h = amb = 0
    for aa in range(1, math.isqrt(-D // 3) + 1):          # reduced forms have a <= sqrt(|D|/3)
        for bb in range(-aa + 1, aa + 1):
            if (bb * bb - D) % (4 * aa): continue
            cc = (bb * bb - D) // (4 * aa)
            if cc < aa or (cc == aa and bb < 0): continue
            if math.gcd(math.gcd(aa, abs(bb)), cc) != 1: continue
            h += 1
            if bb == 0 or bb == aa or aa == cc: amb += 1
    return h, amb
cross = [n for n in range(1, 5001) if (lambda t: t[0] == t[1])(classes(n))]
assert cross == [x for x in EULER if x <= 5000], cross
print("reduced-form cross-check n <= 5000 agrees")
