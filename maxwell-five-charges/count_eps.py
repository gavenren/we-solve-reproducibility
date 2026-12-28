# Vectorized multistart Newton search for the critical points of V_eps (five positive charges).
# Starts: 200k random points (log-uniform radius from 1e-2*eps^2 to 1.25), plus eps^2 * (21 critical points of Phi0).
# All charges positive => every critical point lies in the convex hull of the charges.
import numpy as np, sys
from collections import Counter
s3 = np.sqrt(3)
def setup(eps):
    A = np.array([[1, 0, 0], [-0.5, s3/2, 0], [-0.5, -s3/2, 0], [0, 0, eps], [0, 0, -eps]], float)
    c = 0.75*eps**3 - 5/32*eps**5
    return A, np.array([1, 1, 1, c, c])
def gh(X, A, q):
    g = np.zeros_like(X); H = np.zeros(X.shape[:1] + (3, 3)); sc = np.zeros(len(X)); mind = np.full(len(X), np.inf)
    for a, c in zip(A, q):
        d = X - a; r = np.linalg.norm(d, axis=1)
        g += -c*d/r[:, None]**3
        H += c*(3*d[:, :, None]*d[:, None, :]/r[:, None, None]**5 - np.eye(3)/r[:, None, None]**3)
        sc += c/r**2; mind = np.minimum(mind, r)
    return g, H, sc, mind
def solve(X, A, q, it=300):
    for _ in range(it):
        g, H, sc, mind = gh(X, A, q)
        ok = np.abs(np.linalg.det(H)) > 1e-300
        dx = np.zeros_like(X); dx[ok] = np.linalg.solve(H[ok], -g[ok][:, :, None])[:, :, 0]
        nd = np.linalg.norm(dx, axis=1); f = np.minimum(1, 0.3*mind/np.maximum(nd, 1e-300))
        X = X + dx*f[:, None]
    g, H, sc, mind = gh(X, A, q)
    good = (np.linalg.norm(g, axis=1) < 1e-10*sc) & np.isfinite(X).all(1)
    return X[good], H[good]
rng = np.random.default_rng(0)
# 21 critical points of Phi0 (from lemma2_out.txt, rounded): used only as extra seeds
seeds0 = []
for th in (0, 2*np.pi/3, 4*np.pi/3):
    for (r, z) in [(1/3, 0.5204165), (1/3, -0.5204165), (1/6, 0.3818813), (1/6, -0.3818813)]:
        seeds0.append((r*np.cos(th), r*np.sin(th), z))
for th in (np.pi/3, np.pi, 5*np.pi/3):
    for r in (2.4431518, 0.0568482): seeds0.append((r*np.cos(th), r*np.sin(th), 0))
seeds0 += [(0, 0, 0), (0, 0, 0.3227486), (0, 0, -0.3227486)]
seeds0 = np.array(seeds0)
for eps in map(float, sys.argv[1:]):
    A, q = setup(eps)
    rad = 10**rng.uniform(np.log10(eps**2) - 2, 0.1, 200000)
    v = rng.normal(size=(200000, 3)); v /= np.linalg.norm(v, axis=1)[:, None]
    X0 = np.vstack([v*rad[:, None], eps**2*seeds0])
    sols = []
    for chunk in np.array_split(X0, 40):
        Xs, Hs = solve(chunk, A, q)
        for X, H in zip(Xs, Hs):
            if all(np.linalg.norm(X - Y) > 1e-8*eps**2 for Y, _ in sols): sols.append((X, H))
    idx = Counter(int((np.linalg.eigvalsh(H) < 0).sum()) for _, H in sols)
    mine = min(np.abs(np.linalg.eigvalsh(H)).min() for _, H in sols)
    near = sum(np.linalg.norm(X) < 3*eps**2 for X, _ in sols)
    print(f"eps={eps}: {len(sols)} critical points ({near} within 3*eps^2 of the origin); Morse indices {dict(sorted(idx.items()))}; "
          f"min |Hessian eigenvalue| {mine:.2e}; Euler 1 - m1 + m2 - 5 = {1 - idx[1] + idx[2] - 5}", flush=True)
    if len(sys.argv) == 2:
        for X, H in sorted(sols, key=lambda s: np.linalg.norm(s[0])):
            print("   ", np.array2string(X, precision=9), "index", int((np.linalg.eigvalsh(H) < 0).sum()))
