"""Degrees of iterates of the Bell-Diller-Jonsson map f = g o h on P^2 (arXiv:1907.00675).

g(y1,y2) = ( -y1 (1+y1-y2)/(1-y1-y2), -y2 (1-y1+y2)/(1-y1-y2) ),  h(y1,y2) = (y1^a y2^b, y1^-b y2^a).
deg(f^n) is computed as the degree of f^n restricted to a random line, over F_p, after removing common
factors (correct for a generic line; we use two random lines and check they agree).
The dynamical degree is then compared with the root of BDJ's equation sum_j d_j lambda^-j = 1, d_j = deg h^j.
"""
import sys, random
from flint import nmod_poly
p = 2**31 - 1
a, b = int(sys.argv[1]), int(sys.argv[2])
N = int(sys.argv[3]); M = int(sys.argv[4])
def P(c): return nmod_poly(c, p)
class R:  # reduced fraction of polynomials
    def __init__(s, n, d):
        g = n.gcd(d); s.n = n // g; s.d = d // g
    def __mul__(s, o): return R(s.n * o.n, s.d * o.d)
    def __truediv__(s, o): return R(s.n * o.d, s.d * o.n)
    def __add__(s, o): return R(s.n * o.d + o.n * s.d, s.d * o.d)
    def __neg__(s): return R(-s.n, s.d)
    def __pow__(s, k): return R(s.n ** k, s.d ** k) if k >= 0 else R(s.d ** (-k), s.n ** (-k))
ONE = R(P([1]), P([1]))
def h(y1, y2): return (y1 ** a * y2 ** b, y1 ** (-b) * y2 ** a)
def g(y1, y2):
    den = ONE + (-y1) + (-y2)
    return (-(y1 * (ONE + y1 + (-y2)) / den), -(y2 * (ONE + (-y1) + y2) / den))
def deg(pt):
    y1, y2 = pt
    L = y1.d * y2.d // y1.d.gcd(y2.d)
    coords = [L, y1.n * (L // y1.d), y2.n * (L // y2.d)]
    return max(c.degree() for c in coords)
def run(seed, mapf, N=N):
    rnd = random.Random(seed)
    c = [rnd.randrange(1, p) for _ in range(4)]
    pt = (R(P([c[0], c[1]]), P([1])), R(P([c[2], c[3]]), P([1])))   # line t -> (c0+c1 t, c2+c3 t)
    out = []
    for n in range(1, N + 1):
        pt = mapf(*pt); out.append(deg(pt))
    return out
f = lambda y1, y2: g(*h(y1, y2))
D1, D2 = run(1, f), run(2, f)
assert D1 == D2, (D1, D2)
H = run(3, h, M)
print('deg f^n:', D1)
# exact degrees of the monomial map h^j: rows r1,r2 of A^j, deg = max_{v in {0,r1,r2}} |v - m|_1, m = componentwise min
def mono_deg(j):
    A = [[1, 0], [0, 1]]
    for _ in range(j): A = [[A[0][0]*a - A[0][1]*b, A[0][0]*b + A[0][1]*a], [A[1][0]*a - A[1][1]*b, A[1][0]*b + A[1][1]*a]]
    vs = [(0, 0), tuple(A[0]), tuple(A[1])]
    m = (min(v[0] for v in vs), min(v[1] for v in vs))
    return max(v[0] - m[0] + v[1] - m[1] for v in vs)
assert H == [mono_deg(j) for j in range(1, len(H) + 1)], (H, [mono_deg(j) for j in range(1, len(H)+1)])
print('deg h^j (line method, j<=%d):' % len(H), H)
H = [mono_deg(j) for j in range(1, 400)]
# root of sum_j d_j x^j = 1 with x = 1/lambda, using the computed d_j (truncated series)
lo, hi = 0.0, 1.0
for _ in range(200):
    mid = (lo + hi) / 2
    s = sum(d * mid ** (j + 1) for j, d in enumerate(H))
    lo, hi = (mid, hi) if s < 1 else (lo, mid)
print('lambda from BDJ equation (d_j exact for j<%d): %.6f' % (len(H), 1 / lo))
print('ratios deg f^{n+1}/deg f^n:', ['%.4f' % (D1[i + 1] / D1[i]) for i in range(len(D1) - 1)])
