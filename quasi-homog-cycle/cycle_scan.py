# Gasull Problem 3(ii): x' = y, y' = -x^3 + d x^2 y + y^3. Numerical scan of the return map on the positive x-axis
# (quasi-homogeneous weights (1,2), so the system is invariant under (x, y, t) -> (k x, k^2 y, t/k): every closed orbit
# comes in a scaled family unless isolated... in fact the scaling maps orbits to orbits, so it suffices to look at the
# rotated-family structure). We count sign changes of D(x0) = P(x0) - x0 for x0 on a log grid, for a grid of d.
import numpy as np
from scipy.integrate import solve_ivp
def ret(x0, d):
    f = lambda t, u: [u[1], -u[0]**3 + d*u[0]**2*u[1] + u[1]**3]
    def hit(t, u): return u[1]
    hit.direction = -1; hit.terminal = False
    def esc(t, u): return 1e3 - np.hypot(u[0], u[1]**0.5 if u[1] > 0 else (-u[1])**0.5)
    esc.terminal = True
    so = solve_ivp(f, [0, 200/x0], [x0, 0], events=[hit, esc], rtol=1e-11, atol=1e-13, max_step=0.5/x0)
    ev = [p for p in so.y_events[0] if p[0] > 0 and abs(p[0]-x0) > 0 or True]
    # first crossing of y = 0 upwards with x > 0 after leaving
    for t_, p in zip(so.t_events[0], so.y_events[0]):
        if t_ > 1e-6 and p[0] > 0: return p[0]
    return np.nan

if __name__ == '__main__':
    # for each d, scan x0 until escape; record sign changes of D = P(x0) - x0 (a limit cycle = sign change)
    out = []
    for d in np.round(np.arange(-2.30, 0.001, 0.05), 3):
        xs = np.linspace(0.02, 3.0, 300); D = []
        for x0 in xs:
            r = ret(x0, d)
            if np.isnan(r): break
            D.append(r - x0)
        D = np.array(D); sc = np.where(np.diff(np.sign(D)) != 0)[0]
        roots = [round(float(xs[i]), 3) for i in sc]
        print(f"d={d:+.2f}: scanned x0 up to {xs[len(D)-1]:.2f} before escape, sign changes at x0 ~ {roots}", flush=True)
