"""Numerical check of the reciprocal-kernel inequality (Banuelos, arXiv 2611.41068,
Prop. 4.2 / Lemma 3.2) on the unit disk with a CONSTANT potential a (dq = a dx).

For constant a < j_{0,1}^2 everything is explicit in Fourier modes (x = sqrt(a)):
  K(p,s)  = (1/2pi) sum_n J_n(x r)/J_n(x) e^{in(psi-theta)},  p = r e^{i psi}
  DtN symbol lambda_n = x J_n'(x)/J_n(x) = n - x J_{n+1}(x)/J_n(x)
  N(s,t)  = -(1/2pi) sum_n lambda_n e^{in(theta-phi)}   (off the diagonal)
          = 1/(pi|s-t|^2) + R(s,t)
Checks: R >= 0 (Lemma 3.2), K(p,.) > 0, and D_p = K K / N conditionally negative
semidefinite (Prop. 4.2). Control: a mismatched pair (K for potential a, N for a
different potential) to show the test can fail.
"""
import numpy as np
from scipy.special import jv

def ratios(x, nmax, extra=200):
    # rho_n = J_{n+1}(x)/J_n(x) by backward continued fraction
    rho = np.zeros(nmax + extra + 2)
    for n in range(nmax + extra, -1, -1):
        rho[n] = x / (2 * (n + 1) - x * rho[n + 1])
    return rho[:nmax + 1]

def R_kernel(a, theta, nmax=20000):
    x = np.sqrt(a)
    n = np.arange(nmax + 1)
    lam = n - x * ratios(x, nmax)
    e = lam[1:] - n[1:] + a / (2 * n[1:])          # O(n^-3) remainder
    th = np.atleast_1d(theta)
    s = lam[0] + a * np.log(np.abs(2 * np.sin(th / 2)))  # 2*sum(-a/(2n) cos n th) = a*log|2 sin(th/2)|
    s = s + 2 * np.cos(np.outer(th, n[1:])) @ e
    return -s / (2 * np.pi)

def N_kernel(a, theta):
    return 1 / (np.pi * 4 * np.sin(theta / 2) ** 2) + R_kernel(a, theta)

def K_kernel(a, r, psi, theta, nmax=120):
    x = np.sqrt(a)
    n = np.arange(nmax + 1)
    c = jv(n, x * r) / jv(n, x) if a > 0 else r ** n
    w = np.where(n == 0, 1.0, 2.0) * c
    return (np.cos(np.outer(psi - np.atleast_1d(theta), n)) @ w) / (2 * np.pi)

def max_cond_eig(D):
    m = D.shape[0]
    Q, _ = np.linalg.qr(np.vstack([np.ones(m), np.eye(m)[:-1]]).T)
    B = Q[:, 1:]
    return np.linalg.eigvalsh(B.T @ D @ B).max()

def Dmat(aK, aN, r, psi, th):
    K = K_kernel(aK, r, psi, th)
    d = th[:, None] - th[None, :]
    m = len(th)
    Nm = np.zeros((m, m))
    iu = np.triu_indices(m, 1)
    Nm[iu] = N_kernel(aN, d[iu]); Nm = Nm + Nm.T
    D = np.zeros((m, m))
    D[iu] = (K[:, None] * K[None, :])[iu] / Nm[iu]; D = D + D.T
    return D, K

rng = np.random.default_rng(1)
j01sq = 2.404825557695773 ** 2
print("j_{0,1}^2 =", j01sq)
# sanity: double integral of R equals <1,S1>_q = -2 pi lambda_0 = 2 pi x J1(x)/J0(x); ~ pi a for small a
for a in [0.01, 1.0, 5.0]:
    t = np.linspace(0, 2*np.pi, 20001)[1:-1]
    num = 2*np.pi*np.trapezoid(R_kernel(a, t, nmax=2000), t)
    x = np.sqrt(a)
    print(f"a={a}: 2pi*int R = {num:.6f}, closed form 2pi x J1/J0 = {2*np.pi*x*jv(1,x)/jv(0,x):.6f}, q(D)/(1-d) = {np.pi*a/(1-a/j01sq):.6f}")
th_grid = np.linspace(0.01, np.pi, 400)
for a in [0.0, 1.0, 3.0, 5.0, 5.7]:
    Rv = R_kernel(a, th_grid) if a > 0 else np.zeros_like(th_grid)
    worst = -np.inf; minK = np.inf
    for trial in range(300):
        m = rng.integers(3, 25)
        th = np.sort(rng.uniform(0, 2 * np.pi, m))
        if np.min(np.diff(np.r_[th, th[0] + 2 * np.pi])) < 1e-3: continue
        r = rng.uniform(0, 0.75); psi = rng.uniform(0, 2 * np.pi)
        D, K = Dmat(a, a, r, psi, th)
        minK = min(minK, K.min())
        worst = max(worst, max_cond_eig(D) / np.abs(D).max())
    print(f"a={a:4.1f}  min R={Rv.min():.4e}  min K={minK:.4e}  "
          f"max normalized cond. eigenvalue of D_p = {worst:.3e}")

# control: K from potential 5.0 with N from potential 0 (inconsistent pair)
worst = -np.inf
for trial in range(300):
    m = rng.integers(3, 25)
    th = np.sort(rng.uniform(0, 2 * np.pi, m))
    r = rng.uniform(0, 0.75); psi = rng.uniform(0, 2 * np.pi)
    D, _ = Dmat(5.0, 1e-12, r, psi, th)
    worst = max(worst, max_cond_eig(D) / np.abs(D).max())
print(f"control (K at a=5, N at a=0): max normalized cond. eigenvalue = {worst:.3e}")
