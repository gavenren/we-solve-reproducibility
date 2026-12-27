# Exact proof of k908,b (N=3) via README Lemmas 2-3; last step by specializing X at enough points (b = 1, see README): the pedal triangles of the two focus-inversive triangles, each taken
# w.r.t. its own focus, have equal signed area along the whole 3-periodic family.  Uses python-flint.
#
# Coordinates.  E: x^2/a^2 + y^2/b^2 = 1, foci (-c,0), (c,0), c^2 = a^2 - b^2.
# 3-periodic caustic x^2/A + y^2/B = 1 with
#   A = a^2 (dl-b^2)^2 / D,  B = b^2 (a^2-dl)^2 / D,  D = (a^2-b^2)^2,  dl^2 = a^4 - a^2 b^2 + b^4.
# P1 = (a X, b Y) with X^2 + Y^2 = 1.  The tangents from P1 to the caustic have slopes
#   m = (x y +- s)/(x^2 - A),  s^2 = A y^2 + B x^2 - A B;  we write s = S/D, so
#   S^2 = D (A y^2 + B x^2) D - A B D^2   (a polynomial, below).
# P2, P3 = second intersections of these tangents with E.  We prove exactly:
#   (0) A - B = c^2 (the caustic is confocal),  (1) P2 lies on E,
#   (2) the third side P2P3 is tangent to the caustic, so (P1,P2,P3) is the 3-periodic orbit through P1,
#   (3) k908,b: signed area of pedal(I_{f1}(P), f1) = signed area of pedal(I_{f2}(P), f2).
# Every quantity is a fraction num/den of polynomials in (a,b,c,dl,X,Y,S); after each operation num and den
# are reduced modulo S^2 = ..., Y^2 = 1 - X^2, dl^2 = ..., c^2 = a^2 - b^2 (each step keeps the value in the
# function field, since these are the defining relations), and a common gcd is cancelled.  An identity is
# proved when the reduced numerator of (lhs - rhs) is the zero polynomial; a negative control must not reduce to 0.
import sys, time
import flint
names = ('S', 'Y', 'dl', 'c', 'X', 'a', 'b')
ctx = flint.fmpq_mpoly_ctx.get(names, 'lex')
S, Y, dl, c, X, a, b = ctx.gens()
b = ctx.from_dict({(0,)*7: 1})   # WLOG b = 1: scaling E by k multiplies every A_ped by k^-2 (README)
D = (a**2 - b**2)**2
An, Bn = a**2*(dl - b**2)**2, b**2*(a**2 - dl)**2           # A = An/D, B = Bn/D
x, y = a*X, b*Y
S2 = D*(An*y**2 + Bn*x**2) - An*Bn
REL = [(0, S2), (1, 1 - X**2), (2, a**4 - a**2*b**2 + b**4), (3, a**2 - b**2)]   # (index of variable, value of its square)
def red(p):
    for i, val in REL:
        groups = {}
        for e, co in p.to_dict().items():
            k = e[i]; e2 = list(e); e2[i] = k % 2
            groups.setdefault(k // 2, {})
            t = tuple(e2); groups[k//2][t] = groups[k//2].get(t, 0) + co
        out = ctx.from_dict({})
        pw = {0: ctx.from_dict({(0,)*7: 1})}
        for k in sorted(groups):
            if k not in pw:
                pw[k] = pw[max(j for j in pw if j < k)] * val**(k - max(j for j in pw if j < k))
            out += ctx.from_dict(groups[k]) * pw[k]
        p = out
    return p
class F:
    def __init__(s, n, d=None):
        n = n if isinstance(n, flint.fmpq_mpoly) else ctx.from_dict({(0,)*7: n})
        d = ctx.from_dict({(0,)*7: 1}) if d is None else d
        n, d = red(n), red(d)
        g = n.gcd(d)
        if not g.is_zero() and not g.is_constant():
            n, d = n / g, d / g
        s.n, s.d = n, d
    def __add__(s, o): o = o if isinstance(o, F) else F(o); return F(s.n*o.d + o.n*s.d, s.d*o.d)
    __radd__ = __add__
    def __neg__(s): return F(-s.n, s.d)
    def __sub__(s, o): return s + (-(o if isinstance(o, F) else F(o)))
    def __rsub__(s, o): return F(o) - s
    def __rtruediv__(s, o): return F(o) / s
    def __mul__(s, o): o = o if isinstance(o, F) else F(o); return F(s.n*o.n, s.d*o.d)
    __rmul__ = __mul__
    def __truediv__(s, o): o = o if isinstance(o, F) else F(o); return F(s.n*o.d, s.d*o.n)
t0 = time.time()
def report(name, expr, expect_zero=True):
    z = expr.n.is_zero()
    tag = ('PROVED' if z else 'NOT ZERO') if expect_zero else ('nonzero (control OK)' if not z else 'ZERO (control FAILED)')
    print(f"{name}: {tag}  [numerator terms {len(list(expr.n.terms()))}, {time.time()-t0:.0f}s]", flush=True)
A, B = F(An, D), F(Bn, D)
xF, yF, s = F(x), F(y), F(S, D)
aF, bF, cF = F(a), F(b), F(c)
report("(0) confocal A - B = c^2", A - B - cF*cF)
def second(x1, y1, m):
    k = y1 - m*x1
    x2 = -(2*m*k/(bF*bF)) / (1/(aF*aF) + m*m/(bF*bF)) - x1
    return (x2, m*x2 + k)
mp = (xF*yF + s)/(xF*xF - A); mm = (xF*yF - s)/(xF*xF - A)
P1 = (xF, yF); P2 = second(xF, yF, mp); P3 = second(xF, yF, mm); P = [P1, P2, P3]
report("(1) P2 on E", P2[0]*P2[0]/(aF*aF) + P2[1]*P2[1]/(bF*bF) - 1)
nx, ny = P3[1] - P2[1], P2[0] - P3[0]; pp = nx*P2[0] + ny*P2[1]
report("(2) side P2P3 tangent to caustic", pp*pp - (A*nx*nx + B*ny*ny))

# Lemma 2: A_ped(F) = A(Q) (k1 k2 + k2 k3 + k3 k1), k_i = cr_i / L_i^2.
# Lemma 3: cr_{1,i} cr_{2,i} = B L_i^2 for every side (each side is tangent to the caustic, whose semi-minor axis^2 is B,
# and the product of the distances from the two foci to a tangent line equals B).  Checked exactly here.
# Consequence: A_ped(f_1) = 2 A B^2 A_1^dag / prod_i cr_{2,i} and A_ped(f_2) = 2 A B^2 A_2^dag / prod_i cr_{1,i}, so
#   k908,b  <=>  A_1^dag * prod_i cr_{1,i}  =  A_2^dag * prod_i cr_{2,i}.
def crs(Fx):
    U = [(Pi[0] - Fx, Pi[1]) for Pi in P]
    return U, [U[i][0]*U[(i+1) % 3][1] - U[i][1]*U[(i+1) % 3][0] for i in range(3)]
U1, cr1 = crs(-cF); U2, cr2 = crs(cF)
for i in range(3):
    dx, dy = P[i][0] - P[(i+1) % 3][0], P[i][1] - P[(i+1) % 3][1]
    report(f"Lemma 3 on side {i+1}", cr1[i]*cr2[i] - B*(dx*dx + dy*dy))
def AQ(U, cr):
    uu = [u[0]*u[0] + u[1]*u[1] for u in U]
    return (cr[0]/(uu[0]*uu[1]) + cr[1]/(uu[1]*uu[2]) + cr[2]/(uu[2]*uu[0])) * F(flint.fmpq(1, 2))
lhs = AQ(U1, cr1) * cr1[0] * cr1[1] * cr1[2]; print(f"  lhs built ({time.time()-t0:.0f}s)", flush=True)
rhs = AQ(U2, cr2) * cr2[0] * cr2[1] * cr2[2]; print(f"  rhs built ({time.time()-t0:.0f}s)", flush=True)
# Last step.  N := n1*q2 - n2*q1 (with q1 = d1/g, q2 = d2/g, g = gcd(d1,d2)) is the numerator of lhs - rhs.
# Reduction modulo the relations commutes with specializing X to a number (the relations specialize to the
# relations of the specialized ring, and squarefree monomials in S,Y,dl,c stay a basis).  Writing the reduced N as
# sum_m n_m(a,X) m over the 16 squarefree monomials m, deg_X n_m <= W := the weighted X-degree of N with weights
# X,Y,S -> 1 (each relation replaces v^2 by something of X-weight <= 2 w(v)).  So if the specialized reduced N is 0
# for W+1 distinct values of X, every n_m vanishes identically and N = 0.
n1, n2 = lhs.n, rhs.n
g = lhs.d.gcd(rhs.d); q1, q2 = lhs.d / g, rhs.d / g
iS, iY, iX = 0, 1, 4
def wX(p): return max(e[iX] + e[iY] + e[iS] for e in p.monoms())
W = max(wX(n1) + wX(q2), wX(n2) + wX(q1))
print(f"  X-weight bound W = {W}; numerator sizes {len(n1.monoms())}, {len(n2.monoms())} terms ({time.time()-t0:.0f}s)", flush=True)
REL0 = REL
def spec_check(X0, factor=1):
    global REL
    sub = {'X': X0}
    m1, m2, r1, r2 = (p.subs(sub) for p in (n1, n2, q1, q2))
    REL = [(i, v.subs(sub)) for i, v in REL0]
    out = red(m1*r2 - factor*m2*r1)
    REL = REL0
    return out.is_zero()
print("  negative control (lhs - 2 rhs) at X=3:", "nonzero (control OK)" if not spec_check(3, 2) else "ZERO (control FAILED)", flush=True)
bad = []
for X0 in range(2, W + 3):
    if not spec_check(X0): bad.append(X0)
    if X0 % 10 == 0: print(f"  X0 up to {X0}: failures {bad}  ({time.time()-t0:.0f}s)", flush=True)
print(f"(3) k908,b reduced identity: specialized numerator zero at X0 = 2..{W+2} ({W+1} values): "
      + ("PROVED" if not bad else f"FAILED at {bad}"), flush=True)
