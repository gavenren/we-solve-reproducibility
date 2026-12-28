# Exact proof of the elliptic-billiard invariant k606 for N = 3:
#   Abar_1 * Abar'_2 = Abar_2 * Abar'_1   (equivalently Abar_1/Abar_2 = Abar'_1/Abar'_2),
# where Abar_j is the signed area of the pedal polygon of the 3-periodic orbit P w.r.t. the focus f_j (feet on the
# side lines P_i P_{i+1}) and Abar'_j the same for the outer polygon P' (side lines = tangents to E at P_i).
#
# Coordinates as in elliptic-billiard-n3/prove_908b_final_b1.py: E: x^2/a^2 + y^2/b^2 = 1 with b = 1 (the claim is
# scale invariant), c^2 = a^2 - 1, dl^2 = a^4 - a^2 + 1, caustic x^2/A + y^2/B = 1 with A = a^2(dl-1)^2/D,
# B = (a^2-dl)^2/D, D = (a^2-1)^2; P1 = (aX, Y), Y^2 = 1 - X^2; tangent slopes m = (xy +- S/D)/(x^2 - A) with
# S^2 = D (A_n y^2 + B_n x^2) - A_n B_n, with A_n = A D, B_n = B D.
#
# Strategy (to stay within memory).  Every value is a fraction num/den of polynomials in (S, Y, dl, c, X, a),
# reduced modulo the relations S^2 = .., Y^2 = 1 - X^2, dl^2 = .., c^2 = .. to the canonical form that is
# squarefree in S, Y, dl, c (coefficients in Q[X, a]); common polynomial factors are cancelled.
# Write R for the quotient ring.  Along the expression tree, the UNCANCELLED numerator/denominator (T_n, T_d)
# of every node equals lambda * (n, d) in R for the computed cancelled pair (n, d) and some lambda in R
# (induction over +, -, *, /: each cancellation divides n_raw = g n, d_raw = g d exactly).  Hence if the computed
# numerator of lhs - rhs is 0 in R, so is the uncancelled one, N := T_n(lhs) T_d(rhs) - T_n(rhs) T_d(lhs).
# No domain property of R is needed.
# Specialization: X is set to an integer X0; reducing commutes with this (the relations specialize and the
# squarefree monomials in S, Y, dl, c remain a basis over Q[a]).  A weight tracker run on the same tree (X, Y, S
# weight 1; each relation has X-weight <= 2 w(v), checked) bounds the X-degree of every coefficient n_m(a, X) of N
# by Wx.  If N(X0) = 0 for Wx + 1 integers X0, then every n_m vanishes, N = 0 in R, and evaluating at any real
# configuration (a > 1, P1 on E, either sign of S) gives lhs = rhs wherever the tree denominators (D, x^2 - A,
# 1/a^2 + m^2, ...) are nonzero; by continuity the identity holds on the whole family.
import sys, time
import flint
t0 = time.time()
names = ('S', 'Y', 'dl', 'c', 'X', 'a')
ctx = flint.fmpq_mpoly_ctx.get(names, 'lex')
Sv, Yv, dlv, cv, Xv, av = ctx.gens()
one = ctx.from_dict({(0,)*6: 1})
WEIGHT = (1, 1, 0, 0, 1, 0)   # X-weights of S, Y, dl, c, X, a
def wa(p):
    return max((sum(w*e for w, e in zip(WEIGHT, m)) for m in p.monoms()), default=-10**9)
def symbolic_atoms(aval, Xval=None):
    a = aval
    Xs = Xv if Xval is None else Xval
    D = (a**2 - 1)**2
    An, Bn = a**2*(dlv - 1)**2, (a**2 - dlv)**2
    x, y = a*Xs, Yv
    S2 = D*(An*y**2 + Bn*x**2) - An*Bn
    REL = [(0, S2), (1, 1 - Xs**2), (2, a**4 - a**2 + 1), (3, a**2 - 1)]
    return D, An, Bn, x, y, REL
# weight check of the relations (with a symbolic)
D_, An_, Bn_, x_, y_, REL_ = symbolic_atoms(av)
for (i, val), nm in zip(REL_, ('S', 'Y', 'dl', 'c')):
    assert wa(val) <= 2*WEIGHT[i], (nm, wa(val))
print("relation weights OK:", [(nm, wa(v), 2*WEIGHT[i]) for (i, v), nm in zip(REL_, ('S', 'Y', 'dl', 'c'))], flush=True)

def make_red(REL):
    def red(p):
        for i, val in REL:
            groups = {}
            for e, co in p.to_dict().items():
                k = e[i]; e2 = list(e); e2[i] = k % 2
                t = tuple(e2); groups.setdefault(k // 2, {})
                groups[k//2][t] = groups[k//2].get(t, 0) + co
            out = ctx.from_dict({}); pw = {0: one}
            for k in sorted(groups):
                if k not in pw:
                    j = max(jj for jj in pw if jj < k); pw[k] = pw[j] * val**(k - j)
                out += ctx.from_dict(groups[k]) * pw[k]
            p = out
        return p
    return red

class Fr:
    red = None
    def __init__(s, n, d=None):
        n = n if isinstance(n, flint.fmpq_mpoly) else ctx.from_dict({(0,)*6: n})
        d = one if d is None else d
        n, d = Fr.red(n), Fr.red(d)
        assert not d.is_zero()
        g = n.gcd(d)
        if not g.is_zero() and not g.is_constant():
            n, d = n / g, d / g
        s.n, s.d = n, d
    def __add__(s, o): o = o if isinstance(o, Fr) else Fr(o); return Fr(s.n*o.d + o.n*s.d, s.d*o.d)
    __radd__ = __add__
    def __neg__(s): return Fr(-s.n, s.d)
    def __sub__(s, o): return s + (-(o if isinstance(o, Fr) else Fr(o)))
    def __rsub__(s, o): return Fr(o) - s
    def __mul__(s, o): o = o if isinstance(o, Fr) else Fr(o); return Fr(s.n*o.n, s.d*o.d)
    __rmul__ = __mul__
    def __truediv__(s, o): o = o if isinstance(o, Fr) else Fr(o); return Fr(s.n*o.d, s.d*o.n)
    def __rtruediv__(s, o): return Fr(o) / s
    def iszero(s): return s.n.is_zero()

class Wt:
    # a-weight bounds (num, den) of the UNCANCELLED fraction tree
    def __init__(s, wn, wd=0): s.wn, s.wd = wn, wd
    @staticmethod
    def c(o): return o if isinstance(o, Wt) else Wt(0, 0)
    def __add__(s, o): o = Wt.c(o); return Wt(max(s.wn + o.wd, o.wn + s.wd), s.wd + o.wd)
    __radd__ = __add__
    def __neg__(s): return Wt(s.wn, s.wd)
    def __sub__(s, o): return s + Wt.c(o)
    def __rsub__(s, o): return Wt.c(o) + s
    def __mul__(s, o): o = Wt.c(o); return Wt(s.wn + o.wn, s.wd + o.wd)
    __rmul__ = __mul__
    def __truediv__(s, o): o = Wt.c(o); return Wt(s.wn + o.wd, s.wd + o.wn)
    def __rtruediv__(s, o): return Wt.c(o) / s

def build(T, atom, half):
    # atom(p) turns a polynomial into a number of type T; returns (lhs, rhs) of the k606 identity
    Dp, Anp, Bnp, xp, yp = ATOMS
    A, B = atom(Anp) / atom(Dp), atom(Bnp) / atom(Dp)
    xF, yF, s = atom(xp), atom(yp), atom(Sv) / atom(Dp)
    aF, bF, cF = atom(AVAL), atom(one), atom(cv)
    def second(x1, y1, m):
        k = y1 - m*x1
        x2 = -(2*m*k/(bF*bF)) / (1/(aF*aF) + m*m/(bF*bF)) - x1
        return (x2, m*x2 + k)
    mp = (xF*yF + s)/(xF*xF - A); mm = (xF*yF - s)/(xF*xF - A)
    P = [(xF, yF), second(xF, yF, mp), second(xF, yF, mm)]
    # Pedal area without dividing by |d|^2: for the foot H_i of F on the line through Q_i with direction d_i,
    # H_i - F = (kappa_i / |d_i|^2) rot(d_i) with kappa_i = (Q_i - F) . rot(d_i), rot(d) = (-d_y, d_x), so
    #   2 Abar * prod_k |d_k|^2 = sum_i kappa_i kappa_{i+1} (d_i x d_{i+1}) |d_{i+2}|^2 =: Nn(F).
    # prod_k |d_k|^2 depends only on the lines, not on the focus, so Abar_1/Abar_2 = Nn(f1)/Nn(f2).
    def Nn(Fx, Q, d):
        kap = [(Q[i][0] - Fx)*(-d[i][1]) + Q[i][1]*d[i][0] for i in range(3)]
        cr = [d[i][0]*d[(i+1) % 3][1] - d[i][1]*d[(i+1) % 3][0] for i in range(3)]
        nn = [d[i][0]*d[i][0] + d[i][1]*d[i][1] for i in range(3)]
        tot = kap[0]*kap[1]*cr[0]*nn[2]
        for i in (1, 2):
            tot = tot + kap[i]*kap[(i+1) % 3]*cr[i]*nn[(i+2) % 3]
        return tot
    side = [(P[(i+1) % 3][0] - P[i][0], P[(i+1) % 3][1] - P[i][1]) for i in range(3)]
    tang = [(-(aF*aF)*Pi[1], (bF*bF)*Pi[0]) for Pi in P]
    A1, A2 = Nn(cF, P, side), Nn(-cF, P, side)
    B1, B2 = Nn(cF, P, tang), Nn(-cF, P, tang)
    return A1*B2, A2*B1, P, A, B

# ---- weight pass: X-weights (X, Y, S -> 1) of the uncancelled tree, a and X symbolic ----
AVAL = av
D_, An_, Bn_, x_, y_, REL_ = symbolic_atoms(av)
ATOMS = (D_, An_, Bn_, x_, y_)
lw, rw, _, _, _ = build(Wt, lambda p: Wt(wa(p), 0), Wt(0, 0))
Wx = max(lw.wn + rw.wd, rw.wn + lw.wd)
print(f"X-weight bound of the uncancelled numerator of lhs - rhs: Wx = {Wx}", flush=True)
# ---- specialize X to integers X0 >= 2 (then Y^2 = 1 - X0^2 < 0 is not a square), a stays symbolic ----
lo_, hi_ = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (2, Wx + 2)
bad = []
AVAL = av
for X0 in range(lo_, hi_ + 1):
    Xc = ctx.from_dict({(0,)*6: X0})
    D0, An0, Bn0, x0, y0, REL0 = symbolic_atoms(av, Xc)
    ATOMS = (D0, An0, Bn0, x0, y0)
    Fr.red = staticmethod(make_red(REL0))
    lhs, rhs, P, A, B = build(Fr, lambda p: Fr(p), Fr(flint.fmpq(1, 2)))
    if X0 == lo_:
        aF = Fr(av); cF = Fr(cv)
        print("  X0=%d checks: confocal %s, P2 on E %s, P2P3 tangent to caustic %s" % (X0,
              (A - B - cF*cF).iszero(),
              (P[1][0]*P[1][0]/(aF*aF) + P[1][1]*P[1][1] - 1).iszero(),
              (lambda nx, ny: ((nx*P[1][0] + ny*P[1][1])*(nx*P[1][0] + ny*P[1][1]) - (A*nx*nx + B*ny*ny)).iszero())(P[2][1] - P[1][1], P[1][0] - P[2][0])), flush=True)
        print("  negative control lhs - 2 rhs nonzero:", not (lhs - 2*rhs).iszero(), flush=True)
    z = (lhs - rhs).iszero()
    if not z: bad.append(X0)
    if X0 % 25 == 0 or X0 == lo_ or X0 == hi_ or not z: print(f"  X0 = {X0}: lhs - rhs = 0: {z}  ({time.time()-t0:.0f}s)", flush=True)
print(f"RANGE {lo_}..{hi_}: failures {bad}", flush=True)
