"""Numerical sanity check for Hayman-Lingham Problem 4.30 (Schmeisser's conjecture
restricted to (I) p(0)=0 and (II) monic real p with all lower coefficients <= 0;
all zeros in the closed unit disk). Claimed proved in full by T. Zhang,
arXiv:2611.19084.

For each sampled polynomial we compute
    s(p) = max_{xi in hull(zeros)} min_{p'(zeta)=0} |xi - zeta|
(the max of a convex-in-xi-piecewise function over a polygon is approximated on a
dense triangulated sample of the hull plus its vertices/edges), then run a short
random hill-climb that tries to push s(p) above 1. A value > 1 + 1e-9 would be a
counterexample. This is evidence only, not a proof.
"""
import numpy as np
rng = np.random.default_rng(7)

def hull_pts(z, m=12):
    pts = [z]
    zz = np.array(z)
    # convex combinations: edges and random interior points (Dirichlet)
    k = len(zz)
    for i in range(k):
        for j in range(i+1, k):
            t = np.linspace(0, 1, m)[:, None]
            pts.append(((1-t)*zz[i] + t*zz[j]).ravel())
    pts.append(rng.dirichlet(np.ones(k)*0.3, 400) @ zz)
    return np.concatenate(pts)

def s(z):
    c = np.roots(np.polyder(np.poly(z)))
    P = hull_pts(z)
    return np.abs(P[:, None] - c[None, :]).min(axis=1).max()

def clamp(z):
    r = np.abs(z); return np.where(r > 1, z / r, z)

def sample_I(n):
    z = np.sqrt(rng.uniform(0, 1, n-1)) * np.exp(2j*np.pi*rng.uniform(0, 1, n-1))
    if rng.uniform() < 0.5: z[: rng.integers(1, n)] = np.exp(2j*np.pi*rng.uniform(0, 1, 1))  # boundary-heavy
    return np.concatenate([[0], clamp(z)])

def sample_II(n, tries=2000):
    for _ in range(tries):
        a = -rng.exponential(1, n) * rng.uniform(0, 1) ** 3
        z = np.roots(np.concatenate([[1], a]))
        if np.abs(z).max() <= 1: return z
    return None

worst = {}
for cls in ("I", "II"):
    best = 0
    for n in range(2, 13):
        for _ in range(150):
            z = sample_I(n) if cls == "I" else sample_II(n)
            if z is None: continue
            v = s(z)
            # hill climb
            for _ in range(25):
                if cls == "I":
                    w = z.copy(); w[1:] = clamp(w[1:] + 0.05*(rng.normal(size=n-1) + 1j*rng.normal(size=n-1)))
                else:
                    a = np.poly(z).real[1:] + 0.05*rng.normal(size=n); a = np.minimum(a, 0)
                    w = np.roots(np.concatenate([[1], a]))
                    if np.abs(w).max() > 1: continue
                vw = s(w)
                if vw > v: z, v = w, vw
            best = max(best, v)
    worst[cls] = best
    print(f"class {cls}: max over samples of max_xi min_zeta |xi-zeta| = {best:.6f}")
print("counterexample found:", any(v > 1 + 1e-9 for v in worst.values()))
