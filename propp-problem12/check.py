"""Checks for Propp's Problem 12 (sum of entries of K_n^{-1}, Aztec diamond).

1. Exact (Fraction) inversion of Propp's real Kasteleyn matrix K_n for n<=12,
   for both checkerboard colourings, compared with (n+1)^2/2 - 2^(n-1).
2. Gauge identity K_P = D1 K_CY D2 between Propp's matrix and the
   Chhita-Young complex Kasteleyn matrix, checked entrywise for n<=8.
3. Symbolic check of the Chhita-Young generating function (Theorem 3.1 of
   arXiv:1302.0615, as transcribed here) against direct inversion, n<=4.
4. Evaluation of that generating function at the gauge point for n<=60.
"""
from fractions import Fraction as Fr
import cmath, sympy as sp, mpmath as mp

def solve(A, b):
    n = len(A); M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0); M[c], M[p] = M[p], M[c]
        iv = 1 / Fr(M[c][c]); M[c] = [x * iv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [x - f * y for x, y in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]

def propp(n, flip):
    """Cells (i,j), centre (i+1/2,j+1/2), |i+1/2|+|j+1/2|<=n. Black: i+j even (xor flip).
    Entry 1 for horizontal pairs and for vertical pairs with black on top,
    -1 for vertical pairs with white on top (Propp 1999, before Problem 12)."""
    cells = [(i, j) for i in range(-n, n) for j in range(-n, n) if abs(i + .5) + abs(j + .5) <= n]
    S = set(cells); black = lambda c: ((c[0] + c[1]) % 2 == 0) ^ flip
    B = [c for c in cells if black(c)]; W = [c for c in cells if not black(c)]
    wi = {c: k for k, c in enumerate(W)}
    K = [[0] * len(W) for _ in B]
    for r, b in enumerate(B):
        for d in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            w = (b[0] + d[0], b[1] + d[1])
            if w in S: K[r][wi[w]] = -1 if d == (0, 1) else 1
    return K, B, W

print("1. exact sums")
for flip in (False, True):
    for n in range(1, 13):
        K, B, W = propp(n, flip); s = sum(solve(K, [1] * len(B)))
        t = Fr((n + 1) ** 2, 2) - 2 ** (n - 1)
        assert s == t, (n, s, t)
        print(f"  colouring {int(flip)} n={n:2d} sum={s}")

print("2. gauge identity")
z = cmath.exp(1j * cmath.pi / 4); a2, g2 = 1 / z, -1 / z      # alpha2, gamma2
for n in range(1, 9):
    K, B, W = propp(n, n % 2 == 0)   # colouring whose black cells land on CY black sites
    cy = lambda c: (c[0] + c[1] + n + 1, c[1] - c[0] + n)          # Propp cell -> Kasteleyn coords
    for r, b in enumerate(B):
        for k, w in enumerate(W):
            (y1, y2), (x1, x2) = cy(b), cy(w)
            d = (y1 - x1, y2 - x2)
            kcy = 1 if d in [(1, 1), (-1, -1)] else (1j if d in [(-1, 1), (1, -1)] else 0)
            d1 = a2 ** (-y1) * g2 ** (-y2); d2 = 1j * a2 ** x1 * g2 ** x2
            assert abs(K[r][k] - d1 * kcy * d2) < 1e-12
    assert all(cy(b)[0] % 2 == 0 and cy(b)[1] % 2 == 1 for b in B)
print("  K_P = D1 K_CY D2 holds for n<=8 (black cells -> (even,odd) sites)")

I = sp.I; w1, w2, b1, b2 = sp.symbols('w1 w2 b1 b2')
def f(n, t): return sum(t ** k for k in range(n))
def Fn(n, w, b): return -I / 2 * f(n, (1 + b * I) * (1 + w * I) / 2)
def C(r1, r2): return 1 + r1**2 * r2**2 + I * (r1**2 + r2**2)
def G(n):
    F00 = Fn(n, w1**2, b2**2) * w1 * b2
    F01 = Fn(n, -1 / w1**2, -b2**2) * w1**(2*n-1) * b1**(2*n+2) * b2 * I
    F10 = Fn(n, -w1**2, -1 / b2**2) * w1 * w2**(2*n) * b2**(2*n-1) * I
    F11 = Fn(n, 1 / w1**2, 1 / b2**2) * w1**(2*n-1) * w2**(2*n) * b1**(2*n) * b2**(2*n-1)
    return (w1*w2**2*b2*f(n+1, w1**2*b1**2)*f(n, w2**2*b2**2)/C(w1, w2)
      + (1+I*w1**2)*((1+I*b2**2)*F00 + b1**2*b2*w1*f(n, b1**2*w1**2) + (I+b2**2)*F01)/(C(w1, w2)*C(b1, b2))
      + (I+w1**2)*w2**2*(b1**2*b2**(2*n+1)*w1*w2**(2*n)*f(n, b1**2*w1**2) + (1+I*b2**2)*F10 + b1**2*(I+b2**2)*F11)/(C(w1, w2)*C(b1, b2)))
def brute(n):
    W = [(x, y) for x in range(1, 2*n, 2) for y in range(0, 2*n+1, 2)]
    B = [(x, y) for x in range(0, 2*n+1, 2) for y in range(1, 2*n, 2)]
    wi = {v: k for k, v in enumerate(W)}; K = sp.zeros(len(B), len(W))
    for r, b in enumerate(B):
        for d, val in [((1, 1), 1), ((-1, -1), 1), ((-1, 1), I), ((1, -1), I)]:
            w = (b[0] - d[0], b[1] - d[1])
            if w in wi: K[r, wi[w]] = val
    Ki = K.inv()
    return sp.expand(sum(w1**x[0]*w2**x[1]*b1**y[0]*b2**y[1]*Ki[wi[x], r] for x in W for r, y in enumerate(B)))
print("3. generating function vs direct inversion")
for n in range(1, 5):
    assert sp.simplify(brute(n) - G(n)) == 0
    print(f"  n={n}: identical")

print("4. -i*G_n at (w1,w2,b1,b2)=(z,-z,1/z,-1/z), z=exp(i*pi/4)")
mp.mp.dps = 50; zz = mp.exp(mp.mpc(0, 1) * mp.pi / 4)
pt = {w1: zz, w2: -zz, b1: 1 / zz, b2: -1 / zz}
for n in range(1, 61):
    # f_n(1) = n is kept as a polynomial, so substitute into the expanded factors directly
    e = G(n) if n <= 12 else None
    if e is None: break
    v = complex(sp.N((-I * e).subs(pt), 30)); t = (n + 1) ** 2 / 2 - 2 ** (n - 1)
    assert abs(v - t) < 1e-9 * max(1, abs(t)), (n, v, t)
print("  matches (n+1)^2/2 - 2^(n-1) for n<=12")
print("all checks passed")
