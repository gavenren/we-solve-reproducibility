# k407 (M = f_1), even N: exact Laurent expansion at Q+ (t_0 = 1/eps) of W = sum_i w_i, where L + w_i is the vertex of
# the antipedal polygon of P' from L = f_1. In Tran's model with r = 1 (origin I, O = (d,0), L = (-d nu, 0)):
# the vertex P'_i of P' is the pole of the chord of contact B_{i-1}B_i, i.e. L + a_i/g_i with a_i = A_i - I =
# (u_{i-1}+u_i)/(1+u_{i-1}.u_i) and g_i = 1 - L.a_i = nu (t_i^2 + q)/2; the antipedal line at P'_i is v.a_i = |a_i|^2/g_i,
# so w_i solves v.a_i = |a_i|^2/g_i, v.a_{i+1} = |a_{i+1}|^2/g_{i+1}. Terms with t_0: i = -2..1; with t_{N/2}:
# i = N/2-2..N/2+1 (disjoint for N >= 8).
from gauss_ratfun_w import G, d, nu, I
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
KT = 8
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
t3 = nxt(t1, t2); tm3 = nxt(t0 if False else tm1, tm2)
t3 = t2*(2*k)*(t2*t2+1).inv() - t1; tm3 = tm2*(2*k)*(tm2*tm2+1).inv() - tm1
for (x, y) in ((t2, t3), (tm3, tm2)):
    rel = x*x*y*y + x*x + y*y - x*y*(2*k) + q*q
    assert all(v == 0 for v in rel.c.values()), "curve relation fails"
t = {0: t0, 1: t1, -1: tm1, 2: t2, -2: tm2, 3: t3, -3: tm3}
inv2d = (2*d).inv()
def u(x, y): return ((x*y - c)*inv2d, (x - y)*inv2d)
def g(x): return (x*x + q)*nu*G.w(2).inv()
def avec(a, x, y):   # A_i - I from (t_{i-1}, t_i, t_{i+1})
    p1, p2 = u(a, x); q1, q2 = u(x, y)
    s = (p1*q1 + p2*q2 + 1).inv()
    return ((p1 + q1)*s, (p2 + q2)*s)
def wterm(a, x, y, z):   # (t_{i-1}, t_i, t_{i+1}, t_{i+2})
    A1, A2 = avec(a, x, y); B1, B2 = avec(x, y, z)
    r1 = (A1*A1 + A2*A2)*g(x).inv(); r2 = (B1*B1 + B2*B2)*g(y).inv()
    det = (A1*B2 - A2*B1).inv()
    return ((B2*r1 - A2*r2)*det, (A1*r2 - B1*r1)*det)
qs = {j: t[j].inv()*q for j in t}
tot = None
for i in (-2, -1, 0, 1):
    for src_ in (t, qs):
        wx, wy = wterm(src_[i-1], src_[i], src_[i+1], src_[i+2])
        assert wx.K >= 0 and wy.K >= 0
        tot = [wx, wy] if tot is None else [tot[0] + wx, tot[1] + wy]
for nm, s in zip(("Wx", "Wy"), tot):
    print(nm, ": nonzero principal powers at Q+:", sorted(p for p in s.c if p < 0), "| precision K =", s.K)
