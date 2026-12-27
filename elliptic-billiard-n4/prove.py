# Exact symbolic proofs of N=4 elliptic-billiard invariants (Reznik-Garcia-Koiller, arXiv:2004.12497v11, Tables 5 and 9).
# Simple 4-periodics are parallelograms P1, P2, -P1, -P2 with x1 x2/a^4 + y1 y2/b^4 = 0.
# Symbols: a, b, c (c^2 = a^2 - b^2), vertex P1 = (x, y) with b^2 x^2 + a^2 y^2 = a^2 b^2, and
# r with r^2 = a^6 y^2 + b^6 x^2;  P2 = (-a^4 y / r, b^4 x / r).
# An identity "expr == 0" is proved by putting expr over a common denominator and reducing the numerator
# modulo the three relations (r^2, then y^2, then c^2), which must give the zero polynomial. Denominators are
# nonzero on the family (checked numerically in check_numeric.py), so this proves the identity for every a > b > 0
# and every orbit of the family.
import sys, time, sympy as sp
a, b, c, x, y, r = sp.symbols('a b c x y r')
rels = [(r, a**6*y**2 + b**6*x**2), (y, b**2 - b**2*x**2/a**2), (c, a**2 - b**2)]
def reduce_poly(p):
    p = sp.expand(p)
    for v, val in rels:
        # replace v^2 -> val repeatedly (val has no v)
        p = sp.Poly(p, v); out = 0
        for (k,), co in p.terms():
            out += co.as_expr() * val**(k // 2) * v**(k % 2)
        p = sp.expand(out)
    return sp.expand(sp.numer(sp.together(p)))
def is_zero(expr):
    num = sp.numer(sp.together(expr))
    return reduce_poly(num) == 0
P1 = sp.Matrix([x, y]); P2 = sp.Matrix([-a**4*y/r, b**4*x/r]); P = [P1, P2, -P1, -P2]
foci = {1: sp.Matrix([-c, 0]), 2: sp.Matrix([c, 0])}
area = lambda W: sp.Rational(1, 2)*sum(W[i][0]*W[(i+1) % len(W)][1] - W[(i+1) % len(W)][0]*W[i][1] for i in range(len(W)))
def inv(X, F):
    d = X - F; return F + d / d.dot(d)
def tint(Pa, Pb):   # intersection of the tangents to E at Pa, Pb
    M = sp.Matrix([[Pa[0]/a**2, Pa[1]/b**2], [Pb[0]/a**2, Pb[1]/b**2]]); return M.LUsolve(sp.Matrix([1, 1]))
def antipedal(W, F):
    out = []
    for i in range(len(W)):
        A_, B_ = W[i], W[(i+1) % len(W)]
        M = sp.Matrix([[(A_-F)[0], (A_-F)[1]], [(B_-F)[0], (B_-F)[1]]])
        out.append(M.LUsolve(sp.Matrix([A_.dot(A_-F), B_.dot(B_-F)])))
    return out
def report(name, ok):
    print(f"{name}: {'PROVED' if ok else 'NOT ZERO'}  ({time.time()-t0:.0f}s)", flush=True)
t0 = time.time()
report("P2 on ellipse", is_zero(P2[0]**2/a**2 + P2[1]**2/b**2 - 1))
# reflection law at P1 between -P2 and P2: unit vectors to them make equal angles with the tangent,
# i.e. (U.t)^2 |V|^2 = (V.t)^2 |U|^2 (sign checked numerically) - and the same at P2 between P1 and -P1.
def law(Pm, Q, Pp):
    t = sp.Matrix([-Q[1]/b**2, Q[0]/a**2]); U = Pm - Q; V = Pp - Q
    return (U.dot(t))**2 * V.dot(V) - (V.dot(t))**2 * U.dot(U)
report("reflection law at P1 (squared form)", is_zero(law(-P2, P1, P2)))
report("reflection law at P2 (squared form)", is_zero(law(P1, P2, -P1)))
A = area(P)
Pp = [tint(P[i], P[(i+1) % 4]) for i in range(4)]
for j in (1, 2):
    F = foci[j]; Pd = [inv(X, F) for X in P]; Ad = area(Pd)
    report(f"k804,b (focus f{j}): A*A_dagger = 4", is_zero(A*Ad - 4))
    Apd = area([inv(X, F) for X in Pp])
    report(f"k806,b (focus f{j}): A'_dagger = A_dagger/2", is_zero(2*Apd - Ad))
    ant = antipedal(Pp, F); S = area(ant)
    C0 = sum(ant, sp.zeros(2, 1)) / 4
    cr = [ant[i][0]*ant[(i+1) % 4][1] - ant[i][1]*ant[(i+1) % 4][0] for i in range(4)]
    C2n = sum([cr[i]*(ant[i] + ant[(i+1) % 4]) for i in range(4)], sp.zeros(2, 1))
    report(f"k406,b (focus f{j}): C0(ant(P')) = O", is_zero(C0[0]) and is_zero(C0[1]))
    report(f"k406,b (focus f{j}): C2(ant(P')) = f{j}/3", is_zero(C2n[0] - 6*S*F[0]/3) and is_zero(C2n[1]))
# k812,b: polar polygon Q = antipedal of P_1^dagger w.r.t. f1.  Show cos psi_1 = -cos psi_3 and cos psi_2 = -cos psi_4
# (opposite angles supplementary):
# squared magnitudes equal (exact), opposite signs (numerical, check_numeric.py); hence the sum is 0.
F = foci[1]; Q = antipedal([inv(X, F) for X in P], F)
def dn(i):
    U = Q[i-1] - Q[i]; V = Q[(i+1) % 4] - Q[i]; return U.dot(V), U.dot(U)*V.dot(V)
(d1, n1), (d2, n2), (d3, n3), (d4, n4) = dn(0), dn(1), dn(2), dn(3)
report("k812,b: cos^2 psi_1 = cos^2 psi_3", is_zero(d1**2*n3 - d3**2*n1))
report("k812,b: cos^2 psi_2 = cos^2 psi_4", is_zero(d2**2*n4 - d4**2*n2))
# Stronger exact statement: the polar quadrilateral is cyclic (concyclicity determinant vanishes).  A convex cyclic
# quadrilateral has supplementary opposite angles, so cos psi_1 + cos psi_3 = cos psi_2 + cos psi_4 = 0.
# (Q is convex: it is tangential to the circular caustic; convexity is also confirmed numerically.)
Mc = sp.Matrix([[Q[i][0]**2 + Q[i][1]**2, Q[i][0], Q[i][1], 1] for i in range(4)])
report("k812,b: polar quadrilateral is cyclic", is_zero(Mc.det(method='berkowitz')))
