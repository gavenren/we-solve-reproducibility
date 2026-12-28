# Finer scan for d in [-2.25, -1.80]: locate the escape threshold x* by bisection, then scan D on (0.02, x*) with
# 400 points, refining near x* where the cycle sits close to the escaping separatrix.
import numpy as np
from cycle_scan import ret
for d in np.round(np.arange(-2.25, -1.799, 0.05), 3):
    lo, hi = 0.02, 3.0
    if not np.isnan(ret(hi, d)): print(f"d={d:+.2f}: no escape up to 3"); 
    else:
        for _ in range(40):
            m = (lo+hi)/2
            if np.isnan(ret(m, d)): hi = m
            else: lo = m
    xstar = lo
    xs = np.concatenate([np.linspace(0.02, 0.9*xstar, 200), xstar - np.geomspace(0.1*xstar, 1e-9, 200)])
    D = np.array([ret(x0, d) - x0 for x0 in xs]); ok = ~np.isnan(D)
    sc = np.where(np.diff(np.sign(D[ok])) != 0)[0]
    print(f"d={d:+.2f}: escape threshold x*={xstar:.9f}; D at x*-1e-9: {D[ok][-1]:+.2e}; sign changes at x0 ~ {[round(float(xs[ok][i]), 7) for i in sc]}", flush=True)
