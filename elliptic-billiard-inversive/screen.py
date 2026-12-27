# Numerical screen of Table 9 inversive invariants (k811, k813-k818) over N-periodic families.
import sys; sys.path.insert(0, '/home/user/we-solve-reproducibility/elliptic-billiard-k117-k118')
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import check as C
import numpy as np
from mpmath import mpf
def area(W): W = np.array(W); return 0.5*np.sum(W[:,0]*np.roll(W[:,1],-1) - np.roll(W[:,0],-1)*W[:,1])
def inv(X, F, r2=1.0): d = X - F; return F + r2*d/(d@d)
def foot(F, U, V): d = V - U; return U + ((F-U)@d)/(d@d)*d
def meet(p1, d1, p2, d2):  # intersection of lines p1 + t d1, p2 + s d2
    M = np.array([d1, -d2]).T; t = np.linalg.solve(M, p2 - p1)[0]; return p1 + t*d1
def antiped(W, F):
    n = len(W); out = []
    for i in range(n):
        U, V = W[i], W[(i+1) % n]
        du, dv = U - F, V - F
        out.append(meet(U, np.array([-du[1], du[0]]), V, np.array([-dv[1], dv[0]])))
    return out
def pedal(W, F): n = len(W); return [foot(F, W[i], W[(i+1) % n]) for i in range(n)]
def circfit(W):  # least squares circle through points (polar polygon is cyclic)
    W = np.array(W); A = np.c_[2*W, np.ones(len(W))]; bb = (W**2).sum(1); sol = np.linalg.lstsq(A, bb, rcond=None)[0]
    cen = sol[:2]; return cen, np.sqrt(sol[2] + cen@cen)
def incircle_center(W):  # center of circle tangent to all sides: solve distances equal (least squares)
    from scipy.optimize import least_squares
    W = np.array(W); n = len(W)
    def res(p):
        cen, r = p[:2], p[2]; out = []
        for i in range(n):
            U, V = W[i], W[(i+1) % n]; d = V - U; nrm = np.array([-d[1], d[0]])/np.linalg.norm(d)
            out.append(abs((cen - U)@nrm) - r)
        return out
    p0 = np.r_[W.mean(0), 0.1]; s = least_squares(res, p0, xtol=1e-15, ftol=1e-15, gtol=1e-15); return s.x[:2], s.x[2], max(map(abs, res(s.x)))
a, b = 1.5, 1.0; c = np.sqrt(a*a - b*b); f1 = np.array([-c, 0.])
for N, tau in [(3,1),(4,1),(5,1),(6,1),(7,1),(8,1)]:
    ac, bc = C.caustic(mpf(a), mpf(b), N, tau)
    rows = []
    for k in range(5):
        s = mpf(k)*mpf('0.917') + mpf('0.05')
        Ps, _, _ = C.orbit(mpf(a), mpf(b), ac, bc, s, N)
        P = [np.array([float(p[0]), float(p[1])]) for p in Ps]
        Q = [inv(X, f1) for X in P]; Ad = area(Q)
        pol = antiped(Q, f1); Apol = area(pol)
        cen, r, err = incircle_center(pol)
        dual = [inv(X, cen) for X in pol]; Adual = area(dual)
        n = len(dual); w2 = sum(np.sum((dual[i]-dual[(i+1)%n])**2) for i in range(n))
        Aped = area(pedal(Q, f1)); Aant = area(antiped(P, f1))
        rows.append(dict(k811=w2, k813=Apol/Ad, k814=Apol/Adual, k815=Aped*Adual, k816=Aped/Adual, k817=Ad*Aant, k818=Ad/Aant, tangerr=err))
    print(f"N={N}:", {key: f"{np.mean([r[key] for r in rows]):.6g} ±{np.ptp([r[key] for r in rows]):.1e}" for key in rows[0]})
