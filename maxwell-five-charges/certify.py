# Rigorous count of ALL critical points of the Arathoon-Ball-Kvalheim five-charge potential at eps = 1/10
# (charges 1,1,1 at the unit equilateral triangle, q = 3/4 eps^3 - 5/32 eps^5 at (0,0,+-eps)).
# Method: interval branch and bound with outward rounding (every IEEE result widened by one ulp),
#   - exclusion balls around charges (own field dominates),
#   - exclusion of boxes where a gradient component (natural or mean-value enclosure) misses 0,
#   - Krawczyk test: K(B) inside int(B) => exactly one critical point in B, and it is non-degenerate.
# Positive charges => all critical points lie in the convex hull, contained in [-1/2,1]x[-s3/2,s3/2]x[-eps,eps].
import numpy as np, sys
from fractions import Fraction
inf = np.inf
def dn(x): return np.nextafter(x, -inf)
def up(x): return np.nextafter(x, inf)
class I:
    __slots__ = ('lo', 'hi')
    def __init__(s, lo, hi=None):
        s.lo = np.asarray(lo, float); s.hi = np.asarray(lo if hi is None else hi, float)
    def __add__(s, o):
        o = o if isinstance(o, I) else I(o); return I(dn(s.lo + o.lo), up(s.hi + o.hi))
    __radd__ = __add__
    def __neg__(s): return I(-s.hi, -s.lo)
    def __sub__(s, o):
        o = o if isinstance(o, I) else I(o); return I(dn(s.lo - o.hi), up(s.hi - o.lo))
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        o = o if isinstance(o, I) else I(o)
        p = [s.lo*o.lo, s.lo*o.hi, s.hi*o.lo, s.hi*o.hi]
        return I(dn(np.minimum.reduce(p)), up(np.maximum.reduce(p)))
    __rmul__ = __mul__
    def sq(s):
        a, b = s.lo*s.lo, s.hi*s.hi
        lo = np.where((s.lo <= 0) & (s.hi >= 0), 0.0, dn(np.minimum(a, b)))
        return I(lo, up(np.maximum(a, b)))
    def recip(s):
        assert np.all((s.lo > 0) | (s.hi < 0)); return I(dn(1/s.hi), up(1/s.lo))
    def __truediv__(s, o): return s*(o if isinstance(o, I) else I(o)).recip()
    def sqrt(s):
        assert np.all(s.lo >= 0); return I(dn(np.sqrt(s.lo)), up(np.sqrt(s.hi)))
    def contains0(s): return (s.lo <= 0) & (s.hi >= 0)
    def __getitem__(s, k): return I(s.lo[k], s.hi[k])
def frac(fr): f = float(fr); return I(dn(f) if Fraction(f) > fr else f, up(f) if Fraction(f) < fr else f)
EPS = Fraction(1, 10)
S3H = I(dn(np.sqrt(3)/2), up(np.sqrt(3)/2))
Q = frac(Fraction(3, 4)*EPS**3 - Fraction(5, 32)*EPS**5)
CH = [((I(1.0), I(0.0), I(0.0)), I(1.0)), ((I(-0.5), S3H, I(0.0)), I(1.0)), ((I(-0.5), -S3H, I(0.0)), I(1.0)),
      ((I(0.0), I(0.0), frac(EPS)), Q), ((I(0.0), I(0.0), -frac(EPS)), Q)]
def grad(X):                      # X: tuple of 3 intervals (arrays)
    g = [I(np.zeros_like(X[0].lo))]*3
    for a, c in CH:
        d = [X[i] - a[i] for i in range(3)]
        s = d[0].sq() + d[1].sq() + d[2].sq(); r3 = s*s.sqrt()
        f = c/r3
        g = [g[i] - f*d[i] for i in range(3)]
    return g
def hess(X):
    H = [[I(np.zeros_like(X[0].lo)) for _ in range(3)] for _ in range(3)]
    for a, c in CH:
        d = [X[i] - a[i] for i in range(3)]
        s = d[0].sq() + d[1].sq() + d[2].sq(); r = s.sqrt(); r3 = s*r; r5 = r3*s
        f5 = c*3/r5; f3 = c/r3
        for i in range(3):
            for j in range(3):
                t = f5*(d[i].sq() if i == j else d[i]*d[j])
                H[i][j] = H[i][j] + (t - f3 if i == j else t)
    return H
# exclusion radii: within distance rho of charge j, |E_j| >= c_j/rho^2 > sum_k c_k/(dist_jk - rho)^2 >= |E_others|
fl = lambda iv: (float(iv.lo), float(iv.hi))
pos = [np.array([fl(a[i])[1] for i in range(3)]) for a, _ in CH]; cs = [fl(c) for _, c in CH]
RHO = []
for j in range(5):
    rho = 0.5*min(np.linalg.norm(pos[j] - pos[k]) for k in range(5) if k != j)
    while not cs[j][0]/rho**2 > 1.01*sum(cs[k][1]/(np.linalg.norm(pos[j] - pos[k]) - 1e-12 - rho)**2 for k in range(5) if k != j):
        rho *= 0.9
    RHO.append(rho*0.999)
print("exclusion radii:", RHO)
def run(maxw=1e-9):
    # the hull lies in [-1/2,1]x[-s3/2,s3/2]x[-eps,eps]; pad asymmetrically so that no bisection plane is a symmetry plane
    lo = np.array([[-0.5 - 0.0123, -float(S3H.hi) - 0.00317, -float(frac(EPS).hi) - 0.00213]])
    hi = np.array([[1.0 + 0.0071, float(S3H.hi) + 0.0091, float(frac(EPS).hi) + 0.00377]])
    certified = []; processed = 0; level = 0
    while len(lo):
        level += 1; processed += len(lo)
        X = tuple(I(lo[:, i], hi[:, i]) for i in range(3))
        keep = np.ones(len(lo), bool)
        # 1. inside an exclusion ball (farthest-corner distance < rho)
        for (a, _), rho in zip(CH, RHO):
            far = I(np.zeros(len(lo)))
            for i in range(3):
                e = np.maximum(np.abs(X[i].lo - a[i].lo), np.abs(X[i].hi - a[i].lo)) + (a[i].hi - a[i].lo)
                far = far + I(e).sq()
            keep &= ~(far.hi < rho**2)
        # boxes touching a charge cannot be evaluated: split them
        touch = np.zeros(len(lo), bool)
        for a, _ in CH:
            t = np.ones(len(lo), bool)
            for i in range(3): t &= (X[i].lo <= a[i].hi) & (X[i].hi >= a[i].lo)
            touch |= t
        ev = keep & ~touch
        idx = np.where(ev)[0]
        if len(idx):
            Xe = tuple(x[idx] for x in X)
            g = grad(Xe)
            ex = ~(g[0].contains0() & g[1].contains0() & g[2].contains0())
            # mean value form + Krawczyk on the rest
            rest = np.where(~ex)[0]
            cert = np.zeros(len(idx), bool)
            if len(rest):
                Xr = tuple(x[rest] for x in Xe)
                m = [I((x.lo + x.hi)/2) for x in Xr]
                gm = grad(m); H = hess(Xr)
                dX = [Xr[i] - m[i] for i in range(3)]
                mv = [gm[i] + H[i][0]*dX[0] + H[i][1]*dX[1] + H[i][2]*dX[2] for i in range(3)]
                ex2 = ~(mv[0].contains0() & mv[1].contains0() & mv[2].contains0())
                ex[rest[ex2]] = True
                # Krawczyk
                Hm = np.stack([np.stack([(H[i][j].lo + H[i][j].hi)/2 for j in range(3)], -1) for i in range(3)], -2)
                ok = np.abs(np.linalg.det(Hm)) > 0
                Y = np.zeros_like(Hm); Y[ok] = np.linalg.inv(Hm[ok])
                K = []
                for i in range(3):
                    v = m[i] - (I(Y[:, i, 0])*gm[0] + I(Y[:, i, 1])*gm[1] + I(Y[:, i, 2])*gm[2])
                    for j in range(3):
                        Mij = (1.0 if i == j else 0.0) - (I(Y[:, i, 0])*H[0][j] + I(Y[:, i, 1])*H[1][j] + I(Y[:, i, 2])*H[2][j])
                        v = v + Mij*dX[j]
                    K.append(v)
                inside = ok & ~ex2
                for i in range(3): inside &= (K[i].lo > Xr[i].lo) & (K[i].hi < Xr[i].hi)
                cert[rest[inside]] = True
                for k in np.where(inside)[0]:
                    Hk = Hm[k]; ev_ = np.linalg.eigvalsh((Hk + Hk.T)/2)
                    certified.append(((Xr[0].lo[k] + Xr[0].hi[k])/2, (Xr[1].lo[k] + Xr[1].hi[k])/2, (Xr[2].lo[k] + Xr[2].hi[k])/2,
                                      int((ev_ < 0).sum()), Xr[0].hi[k] - Xr[0].lo[k]))
            done = ex | cert
            keep[idx[done]] = False
        lo, hi = lo[keep], hi[keep]
        if len(lo) == 0: break
        w = hi - lo
        if w.max() < maxw:
            print("UNRESOLVED boxes:", len(lo)); return certified, False, processed
        # bisect widest dimension
        k = np.argmax(w, axis=1); mid = (lo[np.arange(len(lo)), k] + hi[np.arange(len(lo)), k])/2
        lo2, hi2 = lo.copy(), hi.copy(); hi[np.arange(len(lo)), k] = mid; lo2[np.arange(len(lo)), k] = mid
        lo = np.vstack([lo, lo2]); hi = np.vstack([hi, hi2])
        if level % 10 == 0: print(f"level {level}: {len(lo)} boxes pending, {len(certified)} certified, {processed} processed", flush=True)
    return certified, True, processed
cert, complete, n = run()
print("complete:", complete, "| boxes processed:", n, "| certified critical points:", len(cert))
from collections import Counter
print("Morse index counts:", dict(Counter(c[3] for c in cert)))
for c in sorted(cert, key=lambda c: c[0]**2 + c[1]**2 + c[2]**2):
    print("  (%.10f, %.10f, %.10f) index %d box width %.1e" % c)
