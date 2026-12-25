"""Sanity checks for the covariogram problem record (prb_7d1dbf31...).

1. Bianchi's n>=4 counterexample (J. Lond. Math. Soc. 2005, Thm 1.2):
   K = T x T and L = T x (-T) in R^4, T a triangle. Exact planar covariograms
   by convex polygon clipping, g_K(x,y) = g_T(x) g_T(y) = g_L(x,y), plus an
   independent Monte Carlo estimate of g_K, g_L directly in R^4.
2. Non-equivalence: L - K's support function is not linear, and neither is
   h_L(u) - h_K(-u), so L is neither a translate of K nor of -K.
Nothing here checks the n=3 theorem of Liu-Lu-Sun-Yang (arXiv:2612.06120).
"""
import numpy as np
rng = np.random.default_rng(1)
T = np.array([[0.0, 0.0], [1.0, 0.0], [0.2, 0.7]])

def clip(P, Q):  # Sutherland-Hodgman, both convex CCW
    out = list(P)
    for i in range(len(Q)):
        a, b = Q[i], Q[(i + 1) % len(Q)]
        inp, out = out, []
        if not inp: break
        side = lambda p: (b[0]-a[0])*(p[1]-a[1]) - (b[1]-a[1])*(p[0]-a[0])
        for j in range(len(inp)):
            p, q = inp[j], inp[(j + 1) % len(inp)]
            sp, sq = side(p), side(q)
            if sp >= 0: out.append(p)
            if sp * sq < 0:
                t = sp / (sp - sq); out.append(p + t * (q - p))
    return out

def area(P):
    if len(P) < 3: return 0.0
    P = np.array(P); return 0.5 * abs(np.dot(P[:, 0], np.roll(P[:, 1], -1)) - np.dot(P[:, 1], np.roll(P[:, 0], -1)))

def g(P, x):
    return area(clip(P, P + x))

cr = lambda P: (P[1,0]-P[0,0])*(P[2,1]-P[0,1]) - (P[1,1]-P[0,1])*(P[2,0]-P[0,0])
mT = -T  # point reflection is a rotation in R^2, so orientation (CCW) is kept
assert cr(T) > 0 and cr(mT) > 0
worst = 0
for _ in range(2000):
    x = rng.uniform(-1.2, 1.2, 2)
    worst = max(worst, abs(g(T, x) - g(mT, x)))
print(f"max |g_T - g_(-T)| over 2000 planar shifts: {worst:.2e}")

def inside(P, pts):  # pts (N,2), P CCW triangle
    ok = np.ones(len(pts), bool)
    for i in range(3):
        a, b = P[i], P[(i + 1) % 3]
        ok &= (b[0]-a[0])*(pts[:, 1]-a[1]) - (b[1]-a[1])*(pts[:, 0]-a[0]) >= 0
    return ok

def mc(A, B, x, y, N=2_000_000):  # vol((AxB) cap (AxB + (x,y))) by sampling AxB
    u = rng.dirichlet([1, 1, 1], N) @ A; v = rng.dirichlet([1, 1, 1], N) @ B
    frac = np.mean(inside(A, u - x) & inside(B, v - y))
    return frac * area(A) * area(B)

for _ in range(4):
    x, y = rng.uniform(-0.4, 0.4, 2), rng.uniform(-0.4, 0.4, 2)
    ex = g(T, x) * g(T, y)
    print(f"(x,y)=({x.round(3)},{y.round(3)}): exact {ex:.5f}  MC g_K {mc(T,T,x,y):.5f}  MC g_L {mc(T,mT,x,y):.5f}")

h = lambda P, u: (P @ u).max()
def nonlinear(f):  # max deviation of f from a linear functional, fitted on random dirs
    U = rng.normal(size=(400, 4)); vals = np.array([f(u) for u in U])
    c, *_ = np.linalg.lstsq(U, vals, rcond=None); return np.abs(U @ c - vals).max()
hK = lambda u: h(T, u[:2]) + h(T, u[2:])
hL = lambda u: h(T, u[:2]) + h(mT, u[2:])
print("h_L - h_K deviation from linear:", round(nonlinear(lambda u: hL(u) - hK(u)), 4))
print("h_L - h_(-K) deviation from linear:", round(nonlinear(lambda u: hL(u) - hK(-u)), 4))
