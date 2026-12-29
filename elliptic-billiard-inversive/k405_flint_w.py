# k405 (M = f_1), even N: exact Laurent expansion at Q+ (t_0 = 1/eps) of V = sum_i v_i, where L + v_i is the vertex of
# the antipedal polygon of P from L = f_1. In Tran's model with r = 1 (origin I, O = (d,0), L = (-d nu, 0)):
# the vertex P_i of P is L + u_i/h_i, u_i = (cos th_i, sin th_i) the contact normal of side A_iA_{i+1},
# h_i = 1 - u_i.L = nu (t_i t_{i+1} + q)/2; the antipedal line at P_i is v.u_i = 1/h_i, so v_i solves
# v.u_{i-1} = 1/h_{i-1}, v.u_i = 1/h_i. Terms with t_0: i = -1,0,1; with t_{N/2}: i = N/2-1..N/2+1 (disjoint, N >= 6).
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
def h(x, y): return (x*y + q)*nu*G.w(2).inv()
def vterm(a, x, y):   # (t_{i-1}, t_i, t_{i+1})
    a1, a2 = u(a, x); b1, b2 = u(x, y)
    r1 = h(a, x).inv(); r2 = h(x, y).inv()
    det = (a1*b2 - a2*b1).inv()
    return ((b2*r1 - a2*r2)*det, (a1*r2 - b1*r1)*det)
qs = {j: t[j].inv()*q for j in t}
tot = None
for i in (-1, 0, 1):
    for src_ in (t, qs):
        vx, vy = vterm(src_[i-1], src_[i], src_[i+1])
        assert vx.K >= 0 and vy.K >= 0
        tot = [vx, vy] if tot is None else [tot[0] + vx, tot[1] + vy]
for nm, s in zip(("Vx", "Vy"), tot):
    print(nm, ": nonzero principal powers at Q+:", sorted(p for p in s.c if p < 0), "| precision K =", s.K)
