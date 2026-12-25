"""Numerical sanity checks for Y. Li, arXiv:2610.15067 (Erdos #1117, question 2).

Counts maximum-modulus points nu_f(r) on circles |z|=r by dense sampling of
log|f(r e^{it})|, golden-section refinement of each local maximum, and a
relative tolerance test against the global maximum.
"""
import numpy as np
from scipy.optimize import minimize_scalar

def count_max(logabs, r, N=200000, tol=1e-9):
    t = np.linspace(0, 2*np.pi, N, endpoint=False)
    v = logabs(r*np.exp(1j*t))
    idx = np.where((v >= np.roll(v, 1)) & (v >= np.roll(v, -1)))[0]
    h = 2*np.pi/N
    peaks = []
    for i in idx:
        res = minimize_scalar(lambda s: -logabs(r*np.exp(1j*s)),
                              bounds=(t[i]-h, t[i]+h), method='bounded',
                              options={'xatol': 1e-13})
        peaks.append((-res.fun, res.x % (2*np.pi)))
    M = max(p[0] for p in peaks)
    scale = max(1.0, abs(M))
    pts = sorted(s for val, s in peaks if M - val <= tol*scale)
    # merge duplicates
    merged = []
    for s in pts:
        if not merged or min(abs(s-merged[-1]), 2*np.pi-abs(s-merged[-1])) > 1e-6:
            merged.append(s)
    if len(merged) > 1 and 2*np.pi-merged[-1]+merged[0] < 1e-6:
        merged.pop()
    return len(merged)

# Example 9: f_k = exp(z^k - z^{2k}/4): nu = k for r<=1, 2k for r>1
print("Example 9 (sharpness)")
for k in (1, 2, 3, 5):
    la = lambda z, k=k: np.real(z**k - z**(2*k)/4)
    got = [(r, count_max(la, r)) for r in (0.5, 0.9, 1.1, 1.5, 2.0)]
    print(" k=%d" % k, got)

# Example 10: exp(z^n + tau z (1-z^n)^4): nu(1) = n
print("Example 10 (exceptional circle r=1)")
for n, tau in ((3, 0.1), (5, 0.05), (7, 0.12)):
    la = lambda z, n=n, tau=tau: np.real(z**n + tau*z*(1-z**n)**4)
    print(" n=%d tau=%g nu(1)=%d" % (n, tau, count_max(la, 1.0)),
          " nu(0.97)=%d nu(1.03)=%d" % (count_max(la, 0.97), count_max(la, 1.03)))

# Theorem 1 on test functions: nu(r) <= 2k except at isolated radii
print("Theorem 1 bound on a radius grid")
rng = np.random.default_rng(1)
tests = [
    ("1+z+z^5 (k=1)", 1, lambda z: np.log(np.abs(1+z+z**5))),
    ("cos z (k=2)", 2, lambda z: np.log(np.abs(np.cos(z)))),
    ("exp(z^3)+z^7 (k=3)", 3, lambda z: np.log(np.abs(np.exp(z**3)+z**7))),
    ("1+z^2+z^3+exp(z) - z (k=2)", 2, lambda z: np.log(np.abs(np.exp(z)-z+z**3/2+z**2/2+(z**2)/2))),
]
for name, k, la in tests:
    rs = np.linspace(0.3, 6.0, 115)
    nus = [count_max(la, r, N=100000) for r in rs]
    bad = [(round(r, 3), n) for r, n in zip(rs, nus) if n > 2*k]
    print(" %-28s 2k=%d max nu=%d exceed at %s" % (name, 2*k, max(nus), bad))
