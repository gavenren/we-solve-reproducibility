"""Fact 5.6 of arXiv 2612.13040: minimal degree K of a real polynomial with p(0)=1 and
|p(j)|<=eps for integers 1<=j<h, found by linear programming (Chebyshev basis on [0,h]).
The claim K = O(sqrt(h log(1/eps))) is the Buhrman-Cleve-de Wolf-Zalka bound for the
approximate degree of AND; here we only check that K/sqrt(h log(1/eps)) stays bounded
on moderate h, and compare with a plain Chebyshev filter (degree ~ sqrt(h) log(1/eps))."""
import numpy as np
from numpy.polynomial import chebyshev as Ch
from scipy.optimize import linprog
def feasible(h, K, eps):
    js = np.arange(1, h); y = lambda x: 2*np.asarray(x, float)/h - 1
    V = Ch.chebvander(y(js), K); v0 = Ch.chebvander(y([0]), K)[0]
    # variables c (K+1), t ; minimize t s.t. |V c| <= t, v0 c = 1
    n = K+1
    A = np.block([[V, -np.ones((len(js),1))], [-V, -np.ones((len(js),1))]])
    res = linprog(np.r_[np.zeros(n), 1], A_ub=A, b_ub=np.zeros(2*len(js)),
                  A_eq=np.r_[v0, 0][None], b_eq=[1], bounds=[(None,None)]*n+[(0,None)], method="highs")
    return res.status == 0 and res.x[-1] <= eps
def mindeg(h, eps):
    lo, hi = 1, h-1
    while lo < hi:
        m = (lo+hi)//2
        if feasible(h, m, eps): hi = m
        else: lo = m+1
    return lo
for eps in [1e-3, 1e-6]:
    for h in [25, 50, 100, 200, 400]:
        K = mindeg(h, eps)
        print(f"eps={eps:.0e} h={h:4d}: min K={K:4d}  K/sqrt(h ln(1/eps))={K/np.sqrt(h*np.log(1/eps)):.3f}  "
              f"Chebyshev-only degree/sqrt(h ln(1/eps))={(np.sqrt(h)/2*np.log(2/eps))/np.sqrt(h*np.log(1/eps)):.3f}")
