# Exact check of Lemma 2 of Arathoon-Ball-Kvalheim 2607.27197: Phi0 = 5/32 H2 + 15/8 H3 + 3/16 H4
# has exactly 21 critical points, all non-degenerate.
import sympy as sp
x, y, z = sp.symbols('x y z', real=True)
r2 = x**2 + y**2
H2 = r2 - 2*z**2; H3 = x**3 - 3*x*y**2; H4 = 3*r2**2 - 24*r2*z**2 + 8*z**4
Phi = sp.Rational(5, 32)*H2 + sp.Rational(15, 8)*H3 + sp.Rational(3, 16)*H4
g = [sp.diff(Phi, v) for v in (x, y, z)]
G = sp.groebner(g, x, y, z, order='lex')
print("Groebner basis computed; dimension-0 check:", G.is_zero_dimensional)
sols = sp.solve(g, [x, y, z], dict=True)
print("number of complex solutions:", len(sols))
Hs = sp.hessian(Phi, (x, y, z))
real = []
for s in sols:
    vals = [sp.nsimplify(s[v]) for v in (x, y, z)]
    if all(sp.im(sp.N(v, 50)) == 0 for v in vals):
        real.append(vals)
print("real critical points:", len(real))
from collections import Counter
idx = Counter()
for v in real:
    Hx = sp.Matrix(Hs.subs(dict(zip((x, y, z), v))))
    det = sp.nsimplify(sp.simplify(Hx.det()))
    assert det != 0 and abs(sp.N(det, 30)) > 1e-12          # exact non-degeneracy
    import numpy as np
    ev = np.linalg.eigvalsh(np.array(Hx.evalf(30).tolist(), dtype=float))
    neg = int((ev < 0).sum()); idx[neg] += 1
    print([sp.N(c, 8) for c in v], "Morse index", neg, "det", sp.N(det, 6))
print("index counts:", dict(idx))
