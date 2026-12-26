"""Checks of Banuelos 2611.41068 Lemma 4.3 (Kaluza coefficients, regularized Green
kernels) and Lemma 4.4 (column update preserves n_+ <= 1 of reciprocal matrix)."""
import numpy as np
from fractions import Fraction
# Kaluza: a_n = 1/(2n+1), d_n = a_n - sum_{k<n} d_k a_{n-k}
N = 400
a = [Fraction(1, 2*n+1) for n in range(N+1)]
d = [None, a[1]]
for n in range(2, N+1):
    d.append(a[n] - sum(d[k]*a[n-k] for k in range(1, n)))
print("min d_n (n<=%d) =" % N, float(min(d[1:])), " all >= 0:", all(x >= 0 for x in d[1:]),
      " sum d_n =", float(sum(d[1:])), "(-> 1 slowly)")
df = np.array([float(x) for x in d[1:]])
rng = np.random.default_rng(0)
def npos(A, tol=1e-9): 
    w = np.linalg.eigvalsh(A); return int((w > tol*max(1, abs(w).max())).sum())
def cdist(x):
    nx = (x**2).sum(1); dd = ((x[:, None]-x[None])**2).sum(2)
    return 1 + 2*dd/np.outer(1-nx, 1-nx)
worstF, worstP = np.inf, 0
for t in range(300):
    m = rng.integers(2, 15)
    r = np.sqrt(rng.uniform(0, 0.98, m)); ph = rng.uniform(0, 2*np.pi, m)
    x = np.c_[r*np.cos(ph), r*np.sin(ph)]
    c = cdist(x)
    F = sum(df[n-1]*c**(-(2*n-1)) for n in range(1, N+1))
    worstF = min(worstF, np.linalg.eigvalsh(F).min())
    # Green kernel identity G^{-1} = 2pi(c - F) off diagonal (F truncated: tail small)
    off = ~np.eye(m, dtype=bool)
    G = np.arctanh(1/c[off])/(2*np.pi)
    gam = rng.uniform(0.01, 1)
    Ginv_g = 2*np.pi*(c - (1-gam)*F)
    worstP = max(worstP, npos(Ginv_g))
print("min eigenvalue of F over 300 random families:", worstF, "(>= -1e-12 expected)")
print("max n_+ of reciprocal G_gamma matrices:", worstP, "(<= 1 expected)")
# identity check on separated points
x = np.array([[0.1, 0.2], [-0.5, 0.3]]); c = cdist(x)[0, 1]
F = sum(df[n-1]*c**(-(2*n-1)) for n in range(1, N+1))
print("1/G vs 2pi(c-F):", 2*np.pi/np.arctanh(1/c), 2*np.pi*(c-F))
# Lemma 4.4: random M with reciprocal in P, built as Green-type kernels M = 1/(c - F) at random points
worst = 0
for t in range(2000):
    m = rng.integers(2, 10)
    r = np.sqrt(rng.uniform(0, 0.95, m)); ph = rng.uniform(0, 2*np.pi, m)
    x = np.c_[r*np.cos(ph), r*np.sin(ph)]
    c = cdist(x); gam = rng.uniform(0.05, 1)
    F = sum(df[n-1]*c**(-(2*n-1)) for n in range(1, 60))
    M = 1/(c - (1-gam)*F)
    assert npos(1/M) <= 1
    z = rng.integers(m); cc = rng.exponential(5)
    Mt = M + cc*np.outer(M[:, z], M[z, :])
    worst = max(worst, npos(1/Mt))
print("Lemma 4.4: max n_+ after column update over 2000 trials:", worst, "(<= 1 expected)")
# control: a non-rank-one additive update can break it
bad = 0
for t in range(2000):
    m = rng.integers(3, 10)
    r = np.sqrt(rng.uniform(0, 0.95, m)); ph = rng.uniform(0, 2*np.pi, m)
    x = np.c_[r*np.cos(ph), r*np.sin(ph)]
    c = cdist(x); F = sum(df[n-1]*c**(-(2*n-1)) for n in range(1, 60))
    M = 1/(c - 0.5*F); E = rng.exponential(1, (m, m)); E = E + E.T
    bad += npos(1/(M + 5*E)) > 1
print("control: random symmetric positive additive update breaks n_+<=1 in", bad, "of 2000")
