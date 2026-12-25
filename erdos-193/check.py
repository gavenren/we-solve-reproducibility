"""Check the Cambie-Kalviainen walk (arXiv:2609.01766) on a finite prefix.

Builds P_n = (Re w_n, Im w_n, h_n) with u_n = i^{s2(n)}, z_n = sum_{r<n} u_r,
w_n = 2 z_n + c_{alpha_n}, h_n = 4n + alpha_n, and checks
  (a) the set of steps P_{n+1}-P_n (count and bounds),
  (b) identity (4): nu2(|w_n-w_m|^2) = nu2(h_n-h_m) for all m<n,
  (c) no three collinear points, by exact direction hashing.
"""
import sys
from math import gcd
N = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
I = [(1,0),(0,1),(-1,0),(0,-1)]          # i^k as (re, im)
C = [(0,0),(0,1),(-1,1),(-1,0)]          # corners c_0..c_3
P = []; zx = zy = 0
for n in range(N):
    a = bin(n).count('1') % 4
    P.append((2*zx + C[a][0], 2*zy + C[a][1], 4*n + a))
    zx += I[a][0]; zy += I[a][1]
steps = {tuple(q-p for p, q in zip(P[n], P[n+1])) for n in range(N-1)}
assert len(steps) <= 16, steps
assert all(abs(s[0]) <= 2 and abs(s[1]) <= 2 and 1 <= s[2] <= 7 for s in steps)
def nu2(x):
    x = abs(x); k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k
bad4 = 0
for n in range(N):
    for m in range(n):
        dx, dy, dh = (P[n][i]-P[m][i] for i in range(3))
        if nu2(dx*dx+dy*dy) != nu2(dh): bad4 += 1
col = 0
for b in range(N):
    seen = set()
    for c in range(N):
        if c == b: continue
        d = [P[c][i]-P[b][i] for i in range(3)]
        g = gcd(gcd(abs(d[0]), abs(d[1])), abs(d[2]))
        d = tuple(x//g for x in d)
        if d[2] < 0 or (d[2] == 0 and d < (0,0,0)): d = tuple(-x for x in d)
        if d in seen: col += 1
        seen.add(d)
print(f"N={N} distinct steps={len(steps)} identity(4) failures={bad4} collinear triples (counted per middle point)={col}")
