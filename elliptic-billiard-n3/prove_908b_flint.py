# Exact proof of k908,b (N=3): the pedal triangles of the two focus-inversive triangles, each taken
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
def area(W):
    tot = F(0)
    for i in range(3):
        U, V = W[i], W[(i+1) % 3]; tot = tot + U[0]*V[1] - V[0]*U[1]
    return tot * F(flint.fmpq(1, 2))
def inv(Q, Fc):
    dx, dy = Q[0] - Fc[0], Q[1] - Fc[1]; r2 = dx*dx + dy*dy
    return (Fc[0] + dx/r2, Fc[1] + dy/r2)
def foot(Fc, U, V):
    dx, dy = V[0] - U[0], V[1] - U[1]
    t = ((Fc[0] - U[0])*dx + (Fc[1] - U[1])*dy) / (dx*dx + dy*dy)
    return (U[0] + t*dx, U[1] + t*dy)
peds = []
for Fc in ((-cF, F(0)), (cF, F(0))):
    Q = [inv(Pi, Fc) for Pi in P]
    peds.append(area([foot(Fc, Q[i], Q[(i+1) % 3]) for i in range(3)]))
    print(f"  pedal area for one focus built ({time.time()-t0:.0f}s)", flush=True)
report("negative control: A_1ped - 2 A_2ped", peds[0] - 2*peds[1], expect_zero=False)
report("(3) k908,b: A_1ped = A_2ped", peds[0] - peds[1])
