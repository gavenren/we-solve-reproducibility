"""Numerical sanity checks for two 2026 results reported to We-Solve.
(1) Ovals (Suragan, arXiv:2611.31665, Thm 1.1): lambda_1(-d^2/ds^2 + kappa^2) >= 4 pi^2 / l^2 for closed curves,
    with equality for the Benguria-Loss ovals T(s) = (A cos ws + B sin ws)/|...|.
    Random closed curves in R^3: tangent field built from random trigonometric data, closed up, resampled by
    arclength; lambda_1 by a periodic spectral (Fourier) discretisation.
(2) Dittert n=4 (Li-Xiong-Yang, arXiv:2607.29191): phi(A) = prod r_i + prod c_j - per(A) <= 61/32 on the
    simplex of nonnegative 4x4 matrices with entry sum 4, with 61/32 - phi(A) >= |A-U|_F^2/52.
    Random points and local maximisation from random starts."""
import numpy as np, itertools, math
from scipy.optimize import minimize
rng = np.random.default_rng(2026)
def lam1_curve(T, L):
    """T: unit tangents at N equally spaced arclength points of a closed curve of length L."""
    N = len(T); k = np.fft.fftfreq(N, d=L / N) * 2 * np.pi
    dT = np.real(np.fft.ifft(1j * k[:, None] * np.fft.fft(T, axis=0), axis=0))
    kap2 = np.sum(dT ** 2, axis=1)
    F = np.fft.fft(np.eye(N), axis=0); Fi = np.conj(F).T / N
    H = np.real(Fi @ np.diag(k ** 2) @ F) + np.diag(kap2)
    return np.linalg.eigvalsh((H + H.T) / 2)[0]
def random_closed_curve(N=256, modes=4):
    t = np.linspace(0, 2 * np.pi, 4096, endpoint=False)
    X = np.zeros((len(t), 3))
    for m in range(1, modes + 1):
        X += np.outer(np.cos(m * t), rng.normal(size=3)) / m ** 1.5 + np.outer(np.sin(m * t), rng.normal(size=3)) / m ** 1.5
    seg = np.linalg.norm(np.diff(np.vstack([X, X[:1]]), axis=0), axis=1); s = np.concatenate([[0], np.cumsum(seg)])
    L = s[-1]; snew = np.linspace(0, L, N, endpoint=False)
    Xs = np.stack([np.interp(snew, s, np.concatenate([X[:, d], X[:1, d]])) for d in range(3)], axis=1)
    # tangent by spectral differentiation of the arclength-resampled curve, renormalised
    k = np.fft.fftfreq(N, d=L / N) * 2 * np.pi
    T = np.real(np.fft.ifft(1j * k[:, None] * np.fft.fft(Xs, axis=0), axis=0)); T /= np.linalg.norm(T, axis=1)[:, None]
    return T, L
ratios = []
for _ in range(300):
    T, L = random_closed_curve()
    ratios.append(lam1_curve(T, L) / (4 * np.pi ** 2 / L ** 2))
print(f'(1) 300 random closed space curves: min lambda_1 / (4 pi^2/l^2) = {min(ratios):.4f}')
L = 2 * np.pi; N = 512; s = np.linspace(0, L, N, endpoint=False)
for A, B in [((1, 0, 0), (0, 1, 0)), ((1, 0, 0), (0, 0.3, 0)), ((1, 0.2, 0), (0, 0.05, 0))]:
    V = np.outer(np.cos(s), A) + np.outer(np.sin(s), B); T = V / np.linalg.norm(V, axis=1)[:, None]
    print(f'    Benguria-Loss oval A={A}, B={B}: closes up: {np.allclose(T.mean(axis=0), 0, atol=1e-9)}, lambda_1 = {lam1_curve(T, L):.6f} (predicted 1)')
P4 = list(itertools.permutations(range(4)))
def phi(A):
    A = A.reshape(4, 4)
    return np.prod(A.sum(1)) + np.prod(A.sum(0)) - sum(np.prod([A[i, p[i]] for i in range(4)]) for p in P4)
U = np.ones(16) / 4
gap = []
for _ in range(20000):
    A = rng.dirichlet(np.full(16, rng.choice([0.05, 0.3, 1, 5]))) * 4
    gap.append((61 / 32 - phi(A)) - np.sum((A - U) ** 2) / 52)
best = -1
for _ in range(300):
    x0 = rng.dirichlet(np.ones(16)) * 4
    r = minimize(lambda x: -phi(x), x0, method='SLSQP', bounds=[(0, 4)] * 16,
                 constraints=[{'type': 'eq', 'fun': lambda x: x.sum() - 4}])
    best = max(best, -r.fun)
print(f'(2) phi(U4) = {phi(U):.6f} (61/32 = {61/32}); 20000 random points: min of (61/32 - phi) - |A-U|^2/52 = {min(gap):.3e}; '
      f'best local max from 300 starts = {best:.6f}')
