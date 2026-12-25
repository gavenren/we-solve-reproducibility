"""Exact check of the Alpoge counterexample to the Jacobian conjecture
(as written in S. Gao, arXiv:2608.00222, Section 3.4)."""
from sympy import symbols, expand, Matrix, Rational as R, factor, solve
x, y, z = symbols('x y z')
f1 = (1 + x*y)**3*z + y**2*(1 + x*y)*(4 + 3*x*y)
f2 = y + 3*x*(1 + x*y)**2*z + 3*x*y**2*(4 + 3*x*y)
f3 = 2*x - 3*x**2*y - x**3*z
F = Matrix([f1, f2, f3])
J = F.jacobian([x, y, z])
d = expand(J.det())
print("degrees:", [f.as_poly(x, y, z).total_degree() for f in (f1, f2, f3)])
print("det J =", d)
pts = [(0, 0, R(-1, 4)), (1, R(-3, 2), R(13, 2)), (-1, R(3, 2), R(13, 2))]
for p in pts:
    print(p, "->", tuple(F.subs(dict(zip((x, y, z), p)))))
# full fibre over (-1/4,0,0): solve F = target exactly
sol = solve([f1 + R(1, 4), f2, f3], [x, y, z], dict=True)
print("fibre over (-1/4,0,0):", sorted([tuple(s[v] for v in (x, y, z)) for s in sol], key=str))
