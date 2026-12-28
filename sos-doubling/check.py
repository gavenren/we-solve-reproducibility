# Sos Problem 4.2 record: (1) Lev-Smeliansky / Freiman 3k-4 form |A+A| >= min(3|A|-3, |A|+l) (reduced A, min 0, max l,
# gcd 1) checked exhaustively for all A subset [0,16] containing 0; (2) Beatty a_n = floor(sqrt2 n): q_n <= 2 floor(sqrt2 n) - 1
# and q_n/n -> ?, and the density consequence (a_n - a_1)/(d n) <= q_n/n - 1 whenever q_n < 3n - 3.
import itertools, math
from math import gcd
bad = tot = 0
for L in range(1, 17):
    for mid in range(0, 1 << (L - 1)):
        A = [0] + [i for i in range(1, L) if mid >> (i - 1) & 1] + [L]
        g = 0
        for a in A: g = gcd(g, a)
        if g != 1: continue
        tot += 1; s = len({x + y for x in A for y in A}); k = len(A)
        bad += s < min(3 * k - 3, k + L)
print(f"Freiman/Lev-Smeliansky form on all {tot} reduced sets with max <= 16: violations {bad}")
a = [math.floor(math.sqrt(2) * n) for n in range(1, 2001)]; S = set(); worst = 0; viol = 0
for n in range(1, 2001):
    new = a[n - 1]; S |= {new + x for x in a[:n]}
    q = len(S)
    viol += q > 2 * a[n - 1] - 1
    if n >= 10 and q < 3 * n - 3:
        d = 0
        for x in a[:n]: d = gcd(d, x - a[0])
        worst = max(worst, (a[n - 1] - a[0]) / (d * n) - (q / n - 1))
print(f"Beatty floor(sqrt2 n), n <= 2000: q_n <= 2a_n - 1 violations {viol}; q_2000/2000 = {len(S)/2000:.4f}; max of (a_n-a_1)/(dn) - (q_n/n - 1) over n>=10 with q_n<3n-3: {worst:.4f} (<= 0 expected)")
