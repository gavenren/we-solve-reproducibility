"""Independent numerical check of Haim-Kislev--Ostrover (arXiv:2405.16513), Prop. 1.4.

K = regular pentagon with vertices (cos 2pi k/5, sin 2pi k/5); T = K rotated by 90 degrees.
By Theorem 2.2 there (Bezdek--Bezdek / Rudolf characterization),
  c_EHZ(K x T) = min { sum_i h_T(q_{i+1}-q_i) : closed polygon q_1..q_m, m <= 3,
                       that cannot be translated into int K }.
For a polygon shape Q (up to translation) let lam(Q) = max{lam : lam*Q fits in K + t for some t}
(an LP). Then the minimum equals min_Q L(Q) * lam(Q), L = T°-length. We minimise this over
2-gons and 3-gons by multistart local search and compare with the closed form
2 cos(pi/10)(1+cos(pi/5)); then Sys = c^2 / (2 area^2) = (sqrt5+3)/5 > 1.
"""
import numpy as np
from scipy.optimize import linprog, minimize

ang = 2*np.pi*np.arange(5)/5
K = np.c_[np.cos(ang), np.sin(ang)]
T = np.c_[np.cos(ang - np.pi/2), np.sin(ang - np.pi/2)]
# half-planes of K: a_j . x <= b_j
A = []; B = []
for j in range(5):
    p, q = K[j], K[(j+1) % 5]
    n = np.array([q[1]-p[1], p[0]-q[0]]); n /= np.linalg.norm(n)
    A.append(n); B.append(n @ p)
A = np.array(A); B = np.array(B)

def hT(u): return np.max(T @ u)

def L(Q): return sum(hT(Q[(i+1) % len(Q)] - Q[i]) for i in range(len(Q)))

def lam(Q):
    # variables (lam, tx, ty): maximise lam s.t. lam*a.q_i + a.t <= b
    rows = []; rhs = []
    for qi in Q:
        for a, b in zip(A, B):
            rows.append([a @ qi, a[0], a[1]]); rhs.append(b)
    r = linprog([-1, 0, 0], A_ub=rows, b_ub=rhs, bounds=[(0, None), (None, None), (None, None)])
    return r.x[0]

def obj(x, m):
    Q = np.vstack([[0, 0], x.reshape(m-1, 2)])
    l = L(Q)
    if l < 1e-9: return 1e9
    return l * lam(Q)

closed = 2*np.cos(np.pi/10)*(1+np.cos(np.pi/5))
area = 2.5*np.sin(2*np.pi/5)
print("closed form c_EHZ        =", closed)
print("Sys = c^2/(2 area^2)     =", closed**2/(2*area**2), " (sqrt5+3)/5 =", (np.sqrt(5)+3)/5)
rng = np.random.default_rng(0)
for m in (2, 3):
    best = np.inf
    for s in range(400):
        x0 = rng.normal(size=2*(m-1))
        r = minimize(obj, x0, args=(m,), method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-12, maxiter=4000))
        best = min(best, r.fun)
    print(f"min over closed {m}-gons   =", best)
print("diagonal 2-bounce length  =", L(np.array([K[0], K[2]])))
