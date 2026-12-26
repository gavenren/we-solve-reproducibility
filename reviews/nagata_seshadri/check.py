"""Checks for A. Ito, 'Nagata's conjecture and multipoint Seshadri constants via
Newton-Okounkov bodies', arXiv 2612.12634v2.
1. Nodal cubic g = x^2+xy-y^3: parametrization v -> (v^2(v+1), v(v+1)), node with two
   distinct tangents in every characteristic.
2. Prop. 5.1 / 6.1 geometry: area of Q_t is H/2; the three compressions of Sec. 6 turn Q_t
   into Delta(w, H/w), checked by exact slice functions for random rational parameters.
3. Jet separation ranks over F_p (p = 32003) at random points:
   (a) s_r(M(k Sigma_r cap Z^2)) for r = 10: Prop. 7.1 predicts s_r/k -> 1;
   (b) s_10(H^0(P^2, O(k))) for k <= 36: Theorem 1.1/7.2 predict s/k -> 1/sqrt(10) = 0.3162
       from below, and s/k <= 1/sqrt(10) always (volume bound).
"""
import numpy as np, sympy as sp
from fractions import Fraction as Fr
from math import comb, isqrt
import random
# 1
v, x, y = sp.symbols('v x y')
g = x**2 + x*y - y**3
print("1. g(v^2(v+1), v(v+1)) =", sp.expand(g.subs({x: v**2*(v+1), y: v*(v+1)})))
print("   tangent cone x^2+xy =", sp.factor(x**2 + x*y), "(factors x and x+y are distinct lines in every characteristic)")
# 2
def slices_Q(a, b, c):
    # Q_t = conv{(0,0),(a,0),(c,c),(0,b)}; return polygon vertices
    return [(Fr(0), Fr(0)), (a, Fr(0)), (c, c), (Fr(0), b)]
def area(P):
    s = 0
    for i in range(len(P)):
        x1, y1 = P[i]; x2, y2 = P[(i+1) % len(P)]
        s += x1*y2 - x2*y1
    return abs(s)/2
def vslice(P, X):  # vertical slice [lo,hi] of convex polygon at abscissa X
    ys = []
    for i in range(len(P)):
        (x1, y1), (x2, y2) = P[i], P[(i+1) % len(P)]
        if (x1 - X)*(x2 - X) <= 0 and x1 != x2:
            ys.append(y1 + (y2 - y1)*(X - x1)/(x2 - x1))
        elif x1 == x2 == X: ys += [y1, y2]
    return min(ys), max(ys)
random.seed(3); ok = True
for trial in range(300):
    c = Fr(random.randint(1, 20), random.randint(1, 10))
    T = Fr(random.randint(10, 200), 10)  # T >= 1
    H = T*c*c
    w = c*Fr(random.randint(1, 100), 100)
    R = H/w
    j = -(-R // c) - 1          # ceil(R/c) - 1
    b = R - j*c; assert 0 < b <= c
    t = c*T/b - 1; a = c*T - b
    Q = slices_Q(a, b, c)
    assert area(Q) == H/2
    # diagonal compression: Phi(alpha,beta)=(alpha-beta,beta), then C2
    PhiQ = [(px - py, py) for px, py in Q]
    Pt = [(-b, Fr(0)), (a, Fr(0)), (Fr(0), c)]
    for k in range(1, 40):
        X = -b + (a + b)*Fr(k, 40)
        lo, hi = vslice(PhiQ, X); lo2, hi2 = vslice(Pt, X)
        ok &= (hi - lo == hi2 - lo2) and lo2 == 0
    # Psi(delta,beta) = (beta, delta + j beta): vertices of Psi(Pt)
    Ps = [(py, px + j*py) for px, py in Pt]
    # horizontal compression: horizontal slice lengths at q
    def hslice(P, q): 
        lo, hi = vslice([(yy, xx) for xx, yy in P], q); return hi - lo
    q0, q2 = -b, j*c; q1 = a
    tri1 = [(Fr(0), q0), (Fr(0), q2), (w, q1)]
    for k in range(1, 40):
        q = q0 + (q2 - q0)*Fr(k, 40)
        ok &= hslice(Ps, q) == hslice(tri1, q)
    # vertical compression of tri1 gives Delta(w, R)
    for k in range(1, 40):
        X = w*Fr(k, 40)
        lo, hi = vslice(tri1, X)
        ok &= (hi - lo) == R*(1 - Fr(k, 40))
print("2. area(Q_t)=H/2 and compression chain Q_t -> P_t -> Delta(w,H/w) exact on 300 random rational cases:", ok)
# 3
p = 32003
def rank_mod(M):
    M = M.copy() % p; r = 0; rows, cols = M.shape
    for cidx in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i, cidx]: piv = i; break
        if piv is None: continue
        M[[r, piv]] = M[[piv, r]]
        inv = pow(int(M[r, cidx]), p - 2, p)
        M[r] = (M[r] * inv) % p
        nz = np.nonzero(M[:, cidx])[0]
        for i in nz:
            if i != r: M[i] = (M[i] - M[i, cidx]*M[r]) % p
        r += 1
        if r == rows: break
    return r
def separates(monos, pts, m):
    rows = []
    for (x0, y0) in pts:
        for i in range(m+1):
            for jj in range(m+1-i):
                rows.append([comb(A, i)*comb(B, jj)*pow(x0, max(A-i, 0), p)*pow(y0, max(B-jj, 0), p) % p if A >= i and B >= jj else 0 for A, B in monos])
    M = np.array(rows, dtype=np.int64)
    return M.shape[0] <= M.shape[1] and rank_mod(M) == M.shape[0]
def s_r(monos, r, trials=2):
    best = -1
    for _ in range(trials):
        pts = [(random.randrange(1, p), random.randrange(1, p)) for _ in range(r)]
        m = 0
        while separates(monos, pts, m): m += 1
        best = max(best, m - 1)
    return best
r = 10
print("3a. Sigma_r (r=10): k, s_r(M(k Sigma_r)), s/k")
for k in range(1, 7):
    monos = [(A, B) for A in range(k+1) for B in range(r*(k - A) + 1)]   # A + B/r <= k
    s = s_r(monos, r); print(f"     k={k}: s={s}, s/k={s/k:.3f}")
print("3b. P^2, 10 points: k, s_10(O(k)), s/k  (1/sqrt(10) = 0.3162)")
for k in [3, 6, 9, 12, 16, 19, 22, 25, 28]:
    monos = [(A, B) for A in range(k+1) for B in range(k+1-A)]
    s = s_r(monos, 10, trials=1); print(f"     k={k}: s={s}, s/k={s/k:.4f}")
