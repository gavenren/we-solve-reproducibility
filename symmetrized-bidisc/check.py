"""Numerical sanity check for the Carathéodory exhaustion of the symmetrized bidisc
G2 = {(l1+l2, l1*l2): |l1|,|l2|<1}, using the Agler-Young functions
Phi_w(s,p) = (2wp - s)/(2 - ws), |w| <= 1 (here |w| = 1 suffices by the maximum principle in w).
Checks: (a) |Phi_w| < 1 on random points of G2; (b) M(z) = max_w |Phi_w(z)| -> 1 as z -> boundary,
so c_G2(0,z) >= artanh(M(z)) -> infinity (Phi_w(0,0) = 0)."""
import numpy as np
rng = np.random.default_rng(0)
W = np.exp(2j*np.pi*np.arange(4096)/4096)
def M(s, p):
    return np.max(np.abs((2*W*p - s)/(2 - W*s)))
def rand_disc(r=1.0):
    return r*np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())
worst = 0
for _ in range(20000):
    l1, l2 = rand_disc(), rand_disc()
    worst = max(worst, M(l1+l2, l1*l2))
print("(a) max_w |Phi_w| over 20000 random points of G2:", worst, "(< 1)")
print("(b) approach to boundary points (|l1| -> 1, l2 random):")
for _ in range(5):
    th = 2*np.pi*rng.random(); l2 = rand_disc()
    row = []
    for t in [0.9, 0.99, 0.999, 0.9999]:
        l1 = t*np.exp(1j*th)
        m = M(l1+l2, l1*l2); row.append(f"t={t}: M={m:.6f}, artanh={np.arctanh(min(m,1-1e-16)):.3f}")
    print("   ", "; ".join(row))
