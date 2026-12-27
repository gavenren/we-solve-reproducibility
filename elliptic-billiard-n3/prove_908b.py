# Exact proof of k908,b: for N=3, the pedal triangles of the two focus-inversive triangles (each w.r.t. its own focus)
# have equal signed area.
# Setup: E: x^2/a^2+y^2/b^2=1, caustic x^2/A+y^2/B=1 with A=a_c^2, B=b_c^2,
#   a_c = a(dl-b^2)/(a^2-b^2), b_c = b(a^2-dl)/(a^2-b^2), dl^2 = a^4-a^2 b^2+b^4  (3-periodic caustic).
# P1=(x,y) on E; the two tangents from P1 to the caustic have slopes m = (x y +- s)/(x^2-A), s^2 = A y^2 + B x^2 - A B;
# P2, P3 are their second intersections with E. The third side P2P3 is then tangent to the caustic (Poncelet; checked
# exactly below), so (P1,P2,P3) is the 3-periodic orbit through P1.
# Identities are proved by clearing denominators and reducing the numerator modulo
#   s^2 = A y^2 + B x^2 - A B,  y^2 = b^2 - b^2 x^2/a^2,  dl^2 = a^4-a^2 b^2+b^4,  c^2 = a^2-b^2   (in that order).
import time, sympy as sp
a, b, c, x, y, s, dl = sp.symbols('a b c x y s dl')
ac = a*(dl-b**2)/(a**2-b**2); bc = b*(a**2-dl)/(a**2-b**2); A = ac**2; B = bc**2
rels = [(s, A*y**2 + B*x**2 - A*B), (y, b**2 - b**2*x**2/a**2), (dl, a**4 - a**2*b**2 + b**4), (c, a**2 - b**2)]
def reduce_poly(p):
    p = sp.expand(p)
    for v, val in rels:
        p = sp.Poly(p, v); out = 0
        for (k,), co in p.terms():
            out += co.as_expr() * val**(k // 2) * v**(k % 2)
        p = sp.expand(sp.numer(sp.together(out)))
    return p
def is_zero(expr):
    return reduce_poly(sp.numer(sp.together(expr))) == 0
t0 = time.time()
def report(name, ok): print(f"{name}: {'PROVED' if ok else 'NOT ZERO'} ({time.time()-t0:.0f}s)", flush=True)
def second(x1, y1, m):
    k = y1 - m*x1; x2 = -2*m*k/b**2/(1/a**2 + m**2/b**2) - x1; return sp.Matrix([sp.together(x2), sp.together(m*x2 + k)])
mp = (x*y + s)/(x**2 - A); mm = (x*y - s)/(x**2 - A)
P1 = sp.Matrix([x, y]); P2 = second(x, y, mp); P3 = second(x, y, mm); P = [P1, P2, P3]
report("confocal: A - B = a^2 - b^2", is_zero(A - B - (a**2 - b**2)))
report("P2 on E", is_zero(P2[0]**2/a**2 + P2[1]**2/b**2 - 1))
# side P2P3 tangent to the caustic: for the line through U,V with normal n=(V_y-U_y, U_x-V_x), p = n.U,
# tangency iff p^2 = A n_x^2 + B n_y^2.
n = sp.Matrix([P3[1]-P2[1], P2[0]-P3[0]]); p = n.dot(P2)
report("side P2P3 tangent to caustic", is_zero(p**2 - (A*n[0]**2 + B*n[1]**2)))
area = lambda W: sp.Rational(1, 2)*sum(W[i][0]*W[(i+1) % 3][1] - W[(i+1) % 3][0]*W[i][1] for i in range(3))
def inv(X, F):
    d = X - F; return F + d/d.dot(d)
def foot(F, U, V):
    d = V - U; return U + ((F-U).dot(d)/d.dot(d))*d
peds = []
for F in (sp.Matrix([-c, 0]), sp.Matrix([c, 0])):
    Q = [inv(X, F) for X in P]
    peds.append(area([foot(F, Q[i], Q[(i+1) % 3]) for i in range(3)]))
report("k908,b: A_{1,ped}^dagger = A_{2,ped}^dagger", is_zero(peds[0] - peds[1]))
