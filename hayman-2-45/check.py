r"""Numerical check of Hayman-Lingham Problem 2.45 (Zalcman): J_0(z)=1 has at most
one nonzero solution on each ray from 0 (proved by Guo-Hu-Yin, arXiv:2612.11734).

J_0 is even with real Taylor coefficients, so the nonzero roots of J_0-1 are
symmetric under z->-z and z->conj(z); none lie on the axes (J_0<1 on R\{0},
J_0(it)=I_0(t)>1). We locate all roots in the open quarter-box
0<Re z<X, 0<Im z<Y by Newton from a dense grid, confirm the count by the
argument principle on the box boundary, and report the minimum angular gap
between arguments of distinct roots, over all four symmetric copies.
"""
import numpy as np
from scipy.special import jv
X, Y = 400.0, 12.0
f  = lambda z: jv(0, z) - 1
fp = lambda z: -jv(1, z)

roots = []
for x0 in np.arange(0.5, X, 0.25):
    for y0 in np.arange(0.5, Y, 0.5):
        z = complex(x0, y0)
        for _ in range(60):
            d = f(z) / fp(z); z -= d
            if abs(d) < 1e-14 * max(1, abs(z)): break
        if abs(f(z)) < 1e-9 and 1e-6 < z.real < X and 1e-6 < z.imag < Y:
            if all(abs(z - r) > 1e-7 for r in roots): roots.append(z)
roots.sort(key=lambda z: z.real)

def winding(path):
    v = f(path); ang = np.unwrap(np.angle(v)); return (ang[-1] - ang[0]) / (2*np.pi)
eps = 1e-9; N = 400000
seg = lambda a, b: a + (b - a) * np.linspace(0, 1, N)
path = np.concatenate([seg(complex(eps, eps), complex(X, eps)), seg(complex(X, eps), complex(X, Y)),
                       seg(complex(X, Y), complex(eps, Y)), seg(complex(eps, Y), complex(eps, eps))])
w = winding(path)
print(f"roots found by Newton in (0,{X})x(0,{Y}): {len(roots)};  argument-principle count: {w:.4f}")
print("first roots:", [complex(round(r.real,6), round(r.imag,6)) for r in roots[:4]])
print("max Im of found roots:", round(max(r.imag for r in roots), 4))
allr = np.array(roots + [-r for r in roots] + [r.conjugate() for r in roots] + [-r.conjugate() for r in roots])
a = np.sort(np.mod(np.angle(allr), 2*np.pi))
gaps = np.diff(np.concatenate([a, [a[0] + 2*np.pi]]))
print(f"{len(allr)} roots in the full box; min gap between distinct arguments: {gaps.min():.3e} rad")
print("max |J0(z)-1| at roots:", max(abs(f(r)) for r in roots))
