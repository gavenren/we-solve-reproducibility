"""Independent checks for ECON-C73-27-A3 (three-state MFG, nonminimizing selected equilibrium).

1. psi, psi', L: smoothness sanity, psi=0 on [0,2/5], psi=1 on [3/5,1], L=sup psi'.
2. Ambient gradient of G(m) = -psi(m1) + (S-1) psi'(m1) on the simplex (sympy).
3. For N = 2..9: solve the generic symmetric N-player Nash system (focal state, counts of
   the other players) by RK4 in reverse time, with optimal rates [v_i - v_j]_+ and the
   terminal costs (0, psi', psi'). Compare with the manuscript's scalar ODE system w_k.
   The Nash system is a Lipschitz ODE, so its solution is unique; agreement means the
   manuscript's feedback is the Markov-perfect equilibrium given by the Nash system.
4. Bound 0 <= w_k <= L.
5. Absorption probability bound P(K_N > 2(N-1)/5) <= 200/N (exact binomial) and
   E||mu_0 - m0||^2 = 2/(3N).
6. Competitor path: action log(2)/6 - 1 by direct quadrature.
"""
import itertools, math
import numpy as np
import sympy as sp

a, b = 0.4, 0.6
def rho(r): return np.where(r > 0, np.exp(-1/np.where(r > 0, r, 1)), 0.0)
def psi(z): return rho(z-a)/(rho(z-a)+rho(b-z))
zs = np.linspace(-0.2, 1.2, 1400001)
ps = psi(zs); dps = np.gradient(ps, zs)
L = dps.max()
print("psi=0 on [-.2,.4]:", np.abs(ps[zs <= a]).max(), " psi=1 on [.6,1.2]:", np.abs(ps[zs >= b]-1).max())
print("psi monotone:", (np.diff(ps) >= -1e-15).all(), " L = sup psi' ~", round(L, 4))
def dpsi(z): return float(np.interp(z, zs, dps))

# 2. ambient gradient
m1, m2, m3 = sp.symbols('m1 m2 m3'); P = sp.Function('psi')
G = -P(m1) + (m1+m2+m3-1)*sp.diff(P(m1), m1)
grad = [sp.simplify(sp.diff(G, v).subs(m3, 1-m1-m2)) for v in (m1, m2, m3)]
print("grad G on simplex:", grad)

# 3. generic Nash system vs manuscript ODE
def nash(N, steps=4000, h=None):
    confs = [n for n in itertools.product(range(N), repeat=3) if sum(n) == N-1]
    idx = {(i, n): k for k, (i, n) in enumerate((i, n) for i in range(3) for n in confs)}
    keys = list(idx)
    g = np.array([0.0 if i == 0 else (dpsi(n[0]/(N-1)) if h is None else h[n[0]]) for (i, n) in keys])
    def e(n, s, sign):
        n = list(n); n[s] += sign; return tuple(n)
    def rhs(v):
        out = np.zeros_like(v)
        for (i, n), k in idx.items():
            acc = 0.0
            for s in range(3):
                if n[s] == 0: continue
                # opponent in state s sees others' counts n - e_s + e_i
                m = e(e(n, s, -1), i, +1)
                for j in range(3):
                    if j == s: continue
                    r = max(v[idx[(s, m)]] - v[idx[(j, m)]], 0.0)
                    if r == 0.0: continue
                    acc += n[s]*r*(v[idx[(i, e(e(n, s, -1), j, +1))]] - v[k])
            acc -= 0.5*sum(max(v[k]-v[idx[(j, n)]], 0.0)**2 for j in range(3) if j != i)
            out[k] = acc
        return out
    v = g.copy(); h = 1.0/steps
    for _ in range(steps):
        k1 = rhs(v); k2 = rhs(v+h/2*k1); k3 = rhs(v+h/2*k2); k4 = rhs(v+h*k3)
        v = v + h/6*(k1+2*k2+2*k3+k4)
    return idx, v

def wsys(N, steps=4000, hh=None):
    w = np.array([dpsi(k/(N-1)) for k in range(N)]) if hh is None else np.array(hh, float); h = 1.0/steps
    def f(w):
        out = np.zeros_like(w)
        for k in range(N):
            nxt = w[k+1] if k+1 < N else 0.0
            out[k] = (N-1-k)*w[k]*nxt - (N-k-0.5)*w[k]**2
        return out
    traj = [w.copy()]
    for _ in range(steps):
        k1 = f(w); k2 = f(w+h/2*k1); k3 = f(w+h/2*k2); k4 = f(w+h*k3)
        w = w + h/6*(k1+2*k2+2*k3+k4); traj.append(w.copy())
    return w, np.array(traj)

for N in range(2, 10):
    idx, v = nash(N)
    w, traj = wsys(N)
    err = 0.0
    for (i, n), k in idx.items():
        pred = 0.0 if i == 0 else w[n[0]]
        err = max(err, abs(v[k]-pred))
    print(f"N={N}: max |Nash system - manuscript| at t=0 = {err:.2e};  "
          f"min w = {traj.min():.2e}, max w = {traj.max():.4f} (L={L:.4f}); "
          f"w_k(0) data = {[round(dpsi(k/(N-1)),3) for k in range(N)]}")

# 3b. the psi' grid values are mostly 0, so also test the structural claim with
# generic nonnegative terminal data h_k for states 2,3 (state 1 cost 0)
rng = np.random.default_rng(1)
for N in range(2, 8):
    for trial in range(3):
        hk = rng.uniform(0, 3, N)
        idx, v = nash(N, h=hk)
        w, traj = wsys(N, hh=hk)
        err = max(abs(v[k]-(0.0 if i == 0 else w[n[0]])) for (i, n), k in idx.items())
        print(f"generic data N={N} trial {trial}: max diff {err:.2e}, 0<=w<=max h: {traj.min()>=0 and traj.max()<=hk.max()+1e-12}")

# 5. probabilities
for N in [12, 20, 50, 100, 1000]:
    thr = 0.4*(N-1)
    p = sum(math.comb(N, k)*(1/3)**k*(2/3)**(N-k) for k in range(N+1) if k > thr)
    print(f"N={N}: P(A_N^c) = {p:.3e} <= 200/N = {200/N:.3f}: {p <= 200/N}")
N = sp.symbols('N', positive=True)
print("E||mu0-m0||^2 =", sp.simplify(3*sp.Rational(1, 3)*sp.Rational(2, 3)/N))
print("threshold - mean >= N/30 iff N>=12:", sp.solve(sp.Rational(2, 5)*(N-1) - N/3 - N/30, N))

# 6. competitor
c = math.log(2); t = np.linspace(0, 1, 200001)
m23 = np.exp(-c*t)/3
kin = 0.5*np.trapezoid(2*m23*c**2, t)
m1T = 1 - 2/3*math.exp(-c)
print("terminal m1 =", m1T, " psi(m1T) =", float(psi(np.array(m1T))), " energy =", kin, " log2/6 =", c/6,
      " action =", kin - float(psi(np.array(m1T))))
