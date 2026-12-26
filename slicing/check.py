"""Checks for the slicing literature reports (Kipp-Milman arXiv:2611.41211; Klartag-Lehec GAFA 2025).
1. Constants: c_e = 1/2 log(15 pi e/8) - 1/sqrt(10), c_a' = 1/2 log(8 pi e/5) - 1/sqrt(2);
   resulting L_K bounds and section lower bounds e^{c}/sqrt(12).
2. Elementary step: for any probability density f on R, ||f||_inf * sd >= 1/sqrt(12)
   (random step densities), so the maximal hyperplane section of a volume-one body in a
   direction of least variance is >= 1/(sqrt(12) L_K).
3. Known values: L of cube = 1/sqrt(12); exact central sections of the unit cube and
   regular simplex (volume one) by random directions are >= the proved lower bounds.
4. 1-D sanity check of the transport inequalities (3.2), (3.3): for even log-concave
   densities on R (Brenier map = monotone rearrangement, scaled so E tau = 1):
   E (log tau)'^2 <= 1, 3 E tau'^2 <= E tau^2, and v = E(tau-1)^2 <= 1/5.
"""
import numpy as np
from scipy import integrate, optimize, stats, special
ce = 0.5*np.log(15*np.pi*np.e/8) - 1/np.sqrt(10)
ca = 0.5*np.log(8*np.pi*np.e/5) - 1/np.sqrt(2)
print(f"1. c_e = {ce:.5f} (paper 1.07044); even case L_K <= e^-c_e = {np.exp(-ce):.4f}; central section >= e^c_e/sqrt12 = {np.exp(ce)/np.sqrt(12):.4f}")
print(f"   c_a' = {ca:.5f} (paper 0.60026); general L_K <= e^-c_a' = {np.exp(-ca):.4f}; max affine section >= {np.exp(ca)/np.sqrt(12):.4f}")
rng = np.random.default_rng(0)
worst = np.inf
for _ in range(20000):
    k = rng.integers(1, 8); w = rng.uniform(0.1, 2, k); h = rng.uniform(0, 1, k)
    h = h/np.sum(h*w); edges = np.r_[0, np.cumsum(w)]
    m1 = np.sum(h*(edges[1:]**2 - edges[:-1]**2)/2); m2 = np.sum(h*(edges[1:]**3 - edges[:-1]**3)/3)
    worst = min(worst, h.max()*np.sqrt(m2 - m1**2))
print(f"2. min ||f||_inf * sd over 20000 random step densities = {worst:.5f} >= 1/sqrt(12) = {1/np.sqrt(12):.5f}")
# 3. central sections of the unit cube [-1/2,1/2]^n by hyperplane theta^perp: density of <X,theta> at 0
def cube_section(theta, N=200001):
    # density of sum theta_i U_i at 0 via characteristic function: (1/pi) int_0^inf prod sinc(theta_i t/2) dt
    t = np.linspace(0, 400, N)
    phi = np.prod(np.sinc(np.outer(t, theta)/(2*np.pi)), axis=1)
    return integrate.trapezoid(phi, t)/np.pi
mins = []
for n in [3, 5, 10, 20]:
    vals = [cube_section(v/np.linalg.norm(v)) for v in rng.normal(size=(30, n))]
    mins.append((n, min(vals)))
print("3. cube (L=1/sqrt12=%.4f <= %.4f): min central section over random directions:" % (1/np.sqrt(12), np.exp(-ce)), ", ".join(f"n={n}: {m:.4f}" for n, m in mins), f"(bound {np.exp(ce)/np.sqrt(12):.4f})")
# 4. 1-D transport checks
def check1d(logf, name):
    Z = integrate.quad(lambda x: np.exp(logf(x)), -np.inf, np.inf)[0]
    xs = np.linspace(-30, 30, 600001); fx = np.exp(logf(xs))/Z
    F = np.cumsum(fx)*(xs[1]-xs[0]); F /= F[-1]
    zs = np.linspace(-7, 7, 14001); Phi = stats.norm.cdf(zs)
    T = np.interp(Phi, F, xs)
    tau = np.gradient(T, zs); rho = stats.norm.pdf(zs); dz = zs[1]-zs[0]
    s = np.sum(tau*rho)*dz; tau = tau/s   # position: E tau = 1 (scale A)
    dtau = np.gradient(tau, zs); dlog = np.gradient(np.log(tau), zs)
    E = lambda g: np.sum(g*rho)*dz
    print(f"4. {name:24s}: E(log tau)'^2 = {E(dlog**2):.4f} (<=1), 3E tau'^2 = {3*E(dtau**2):.4f} <= E tau^2 = {E(tau**2):.4f}, v = {E((tau-1)**2):.4f} (<=0.2)")
check1d(lambda x: -x**4, "exp(-x^4)")
check1d(lambda x: -np.abs(x)**1.5 - 0.5*x**2, "exp(-|x|^1.5 - x^2/2)")
check1d(lambda x: -2*np.log(np.cosh(x)), "sech^2 (logistic)")
check1d(lambda x: -x**6/6 - x**2, "exp(-x^6/6 - x^2)")
