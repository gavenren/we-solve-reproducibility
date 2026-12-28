# k307: exact Laurent expansion at Q+ (t_0 = 1/eps) of the pedal moment T(m) and pedal area of P' from M = L + m,
# in Tran's tangent-length model with r = 1 (see k307_poles.py header for the model), with d and nu SYMBOLIC
# (field Q(i)(d,nu), python-flint) at integer points m = (m1, m2). The principal parts are polynomials of
# total degree <= 3 in m, so their vanishing at the 10 points m1+m2 <= 3 implies vanishing for all m.
import time
from gauss_ratfun import G, d, nu, I
one = G.w(1)
c = d*d*nu + one/nu; k = c + 1; q = one/nu - d*d*nu; l = -(d*nu)
K = 1
class L:
    def __init__(s, dd, K_):
        s.K = K_; s.c = {p: v for p, v in dd.items() if p < K_ and v != 0}
    def _w(s, o): return o if isinstance(o, L) else L({0: G.w(o) if not isinstance(o, G) else o}, s.K)
    def __add__(s, o):
        o = s._w(o); out = dict(s.c)
        for p, v in o.c.items(): out[p] = out[p] + v if p in out else v
        return L(out, min(s.K, o.K))
    __radd__ = __add__
    def __neg__(s): return L({p: -v for p, v in s.c.items()}, s.K)
    def __sub__(s, o): return s + (-s._w(o))
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        if not isinstance(o, L):
            o = G.w(o) if not isinstance(o, G) else o
            return L({p: v*o for p, v in s.c.items()}, s.K)
        Kn = min(s.K + (min(o.c) if o.c else 0), o.K + (min(s.c) if s.c else 0))
        out = {}
        for p, v in s.c.items():
            for p2, v2 in o.c.items():
                if p+p2 < Kn: out[p+p2] = out[p+p2] + v*v2 if p+p2 in out else v*v2
        return L(out, Kn)
    __rmul__ = __mul__
    def inv(s):
        lo = min(s.c); a0i = s.c[lo].inv(); rel = s.K - lo
        u = L({p-lo: v*a0i for p, v in s.c.items() if p != lo}, rel)
        res = L({0: one}, rel); pw = L({0: one}, rel)
        for _ in range(rel):
            pw = pw*u*(-1); res = res + pw
        return L({p-lo: v*a0i for p, v in res.c.items()}, rel - lo)
KT = 7
def root(y0):
    # (1+e^2) y^2 - 2k e y + 1 + q^2 e^2 = 0, y = sum y_n e^n, y_0 = +-i: order-by-order
    y = [y0]
    for n in range(1, KT):
        rest = G.w(0)
        for a in range(1, n): rest = rest + y[a]*y[n-a]
        for a in range(0, n-1): rest = rest + y[a]*y[n-2-a]
        rest = rest - 2*k*y[n-1]
        if n == 2: rest = rest + q*q
        y.append(-rest/(2*y0))
    return L({j: v for j, v in enumerate(y)}, KT)
t0 = L({-1: one}, KT); t1 = root(I); tm1 = root(-I)
def nxt(a, b): return b*(2*k)*(b*b+1).inv() - a
t2 = nxt(t0, t1); tm2 = nxt(t0, tm1)
for (x, y) in ((t0, t1), (t1, t2), (tm1, t0), (tm2, tm1)):
    rel = x*x*y*y + x*x + y*y - x*y*(2*k) + q*q
    assert all(v == 0 for v in rel.c.values()), "curve relation fails"
t = {0: t0, 1: t1, -1: tm1, 2: t2, -2: tm2}
inv2d = (2*d).inv()
def compute(M1, M2):
    global m1, m2
    m1 = G.w(M1); m2 = G.w(M2)
    def b(x, y): return ((x*y - c)*inv2d - l, (x - y)*inv2d)
    def term(x, y, z):
        b0 = b(x, y); b1 = b(y, z)
        cr = b0[0]*b1[1] - b0[1]*b1[0]
        g0 = 1 - (b0[0]*m1 + b0[1]*m2); g1 = 1 - (b1[0]*m1 + b1[1]*m2)
        pre = cr*g0*g1*(x*x*y*y*y*z*z*(nu*nu*nu)).inv()
        return pre*(g0*b0[0]*z + g1*b1[0]*x), pre*(g0*b0[1]*z + g1*b1[1]*x), cr*g0*g1*(x*y*y*z*(2*nu*nu)).inv()
    qs = {j: t[j].inv()*q for j in t}
    groups = [(t[-2], t[-1], t[0]), (t[-1], t[0], t[1]), (t[0], t[1], t[2]),
              (qs[-2], qs[-1], qs[0]), (qs[-1], qs[0], qs[1]), (qs[0], qs[1], qs[2])]
    tot = None
    for g in groups:
        out = term(*g)
        assert all(o.K >= 0 for o in out), [o.K for o in out]
        tot = list(out) if tot is None else [tot[j] + out[j] for j in range(3)]
    return tot

pts = [(i, j) for i in range(4) for j in range(-3, 4) if i + abs(j) <= 3]
R = {}
for p in pts:
    tot = compute(*p)
    for name, ser in zip(("Tx", "Ty", "A"), tot):
        bad = [e for e in ser.c if e < -1]
        assert not bad, (p, name, bad)
        R[(name,) + p] = ser.c.get(-1, G.w(0))
print("principal parts: only simple poles at all %d points m (incl. the 10-point set i,j>=0, i+j<=3)" % len(pts))
ok = True
for (i, j) in pts:
    if j <= 0: continue
    ok &= R[("Tx", i, j)] == R[("Tx", i, -j)]
    ok &= R[("Ty", i, j)] == -R[("Ty", i, -j)]
    ok &= R[("A", i, j)] == R[("A", i, -j)]
for i in range(4):
    ok &= R[("Ty", i, 0)] == 0
print("residue parity: res Tx, res A even in m2, res Ty odd in m2:", ok)
