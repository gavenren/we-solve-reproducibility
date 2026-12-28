# Numerical check: gamma = unit circle, Gamma = oval {u/lambda_max(Re(e^{-i phi} A))} of the cubic
# F = det(I - x Re A - y Im A) = 0 (A in S_3 from cubic_build.py). Checks: the oval lies on F = 0, grad F != 0 there,
# it is strictly convex and surrounds the unit circle, and the Poncelet map P (tangent to the unit circle, next point
# of Gamma, counterclockwise choice) satisfies P^4 = id. Negative control: 0.97*A (not in S_3) does not close.
import numpy as np
from mpmath import mp
def build(scale=1.0):
    A = scale*np.array([[3/5, 4/5, 0], [0, 0, 12/13], [0, 0, -5/13]], dtype=complex)
    ReA = (A + A.conj().T)/2; ImA = (A - A.conj().T)/(2j)
    def lam(phi):
        return np.linalg.eigvalsh(np.cos(phi)*ReA + np.sin(phi)*ImA)
    def r(phi): return 1/lam(phi)[-1]
    def F(px, py): return np.linalg.det(np.eye(3) - px*ReA - py*ImA).real
    return lam, r, F
def poncelet(p, r):
    # tangents from p to the unit circle: tangent points at angles arg(p) +- arccos(1/|p|); take the counterclockwise one
    R = abs(p); al = np.arccos(1/R); th = np.angle(p) + al
    T = np.exp(1j*th); d = (T - p)/abs(T - p)
    inside = lambda q: abs(q) < r(np.angle(q))
    lo, hi = abs(T - p), abs(T - p)
    while inside(p + hi*d): hi *= 1.5
    for _ in range(200):
        mid = (lo + hi)/2
        if inside(p + mid*d): lo = mid
        else: hi = mid
    return p + lo*d
for scale in (1.0, 0.97):
    lam, r, F = build(scale)
    phis = np.linspace(0, 2*np.pi, 2000, endpoint=False)
    pts = np.array([r(f)*np.exp(1j*f) for f in phis])
    if scale == 1.0:
        resid = max(abs(F(q.real, q.imag)) for q in pts)
        h = 1e-6
        grad = min(np.hypot((F(q.real+h,q.imag)-F(q.real-h,q.imag))/(2*h), (F(q.real,q.imag+h)-F(q.real,q.imag-h))/(2*h)) for q in pts)
        gaps = min(np.diff(l)[-1] for l in (lam(f) for f in phis))
        # convexity: cross products of successive edges all positive
        e = np.diff(np.append(pts, pts[0])); cr = (e[:-1].conj()*e[1:]).imag
        print(f"|F| on oval <= {resid:.1e}; min |grad F| = {grad:.3f}; min gap lambda_max - next = {gaps:.3f}")
        print(f"convex: all turns positive = {bool((cr > 0).all())}; min |Gamma| = {abs(pts).min():.4f} (> 1 means it surrounds the unit circle)")
    errs = []
    for f in np.linspace(0, 2*np.pi, 25, endpoint=False):
        p0 = r(f)*np.exp(1j*f); p = p0
        for _ in range(4): p = poncelet(p, r)
        errs.append(abs(p - p0))
    print(f"scale {scale}: max |P^4(p) - p| over 25 start points = {max(errs):.2e}")
