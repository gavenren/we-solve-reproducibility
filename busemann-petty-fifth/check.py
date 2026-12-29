# Sanity checks for the fifth Busemann-Petty problem (record prb_66ca2b3a...): the product
# h_K(u) * vol_{n-1}(K cap u^perp) is constant for centred ellipsoids, varies for a non-ellipsoid,
# and the planar regular hexagon shows that n >= 3 is needed (Shao, arXiv:2612.41854, Sec. 1.1).
import numpy as np
from math import gamma, pi
rng = np.random.default_rng(1)
kappa = lambda j: pi**(j/2)/gamma(j/2+1)
def ellipsoid_products(n, trials=200):
    B = rng.normal(size=(n, n)); A = B@B.T + n*np.eye(n)        # K = {x : x^T A x <= 1}
    Ai = np.linalg.inv(A); vals = []
    for _ in range(trials):
        u = rng.normal(size=n); u /= np.linalg.norm(u)
        h = np.sqrt(u@Ai@u)
        Q = np.linalg.svd(u.reshape(1, -1))[2][1:].T                # orthonormal basis of u^perp
        sec = kappa(n-1)/np.sqrt(np.linalg.det(Q.T@A@Q))
        vals.append(h*sec)
    vals = np.array(vals); return vals.min(), vals.max()
for n in (3, 4, 5, 6):
    lo, hi = ellipsoid_products(n); print("ellipsoid n=%d: product range [%.12f, %.12f], rel spread %.1e" % (n, lo, hi, (hi-lo)/hi))
# non-ellipsoid: unit l^4 ball in R^3, section area by polar integration, support by Hoelder (dual exponent 4/3)
def l4_product(u, M=4000):
    h = np.sum(np.abs(u)**(4/3))**(3/4)
    Q = np.linalg.svd(u.reshape(1, -1))[2][1:].T
    t = np.linspace(0, 2*pi, M, endpoint=False); dirs = np.outer(np.cos(t), Q[:, 0]) + np.outer(np.sin(t), Q[:, 1])
    rho = np.sum(dirs**4, axis=1)**(-1/4); area = 0.5*np.mean(rho**2)*2*pi
    return h*area
P = [l4_product(np.array(v)/np.linalg.norm(v)) for v in ([1, 0, 0], [1, 1, 0], [1, 1, 1])]
print("l^4 ball n=3: products along e1, (1,1,0), (1,1,1):", ["%.6f" % p for p in P])
# planar hexagon: in R^2 the 'section' K cap u^perp is a segment of length 2 rho_K(Ru)
V = np.array([[np.cos(k*pi/3), np.sin(k*pi/3)] for k in range(6)])
def hex_h(u): return np.max(V@u)
def hex_rho(u):   # radial function of the regular hexagon with circumradius 1
    a = np.arctan2(u[1], u[0]) % (pi/3); return np.cos(pi/6)/np.cos(a - pi/6)
pr = []
for th in np.linspace(0, 2*pi, 721):
    u = np.array([np.cos(th), np.sin(th)]); w = np.array([-u[1], u[0]]); pr.append(hex_h(u)*2*hex_rho(w))
print("hexagon n=2: product range [%.12f, %.12f]" % (min(pr), max(pr)))
