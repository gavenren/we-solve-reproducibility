# Quadratic extension Q(i)(r)(y), y^2 = F(r) = r (r^2+1)(1+2r-r^2), for the N = 8 elliptic closure component
# (second quartic factor in d^2 nu^2): nu = (r^2-1)(r+1)^2/(4r), d^2 nu^2 = r^2 - nu = F(r)/(4r^2), so d nu = y/(2r).
# Elements p + q*y with p, q in Q(i)(r) (class G of gauss_ratfun_w, variable w = r).
import gauss_ratfun_w as base
B = base.G
Rv = B(base.D_, red=False)
Fr = Rv*(Rv*Rv + 1)*(1 + Rv*2 - Rv*Rv)
class G:
    __slots__ = ('p', 'q')
    def __init__(s, p, q=None): s.p = p; s.q = B.w(0) if q is None else q
    @staticmethod
    def w(o):
        if isinstance(o, G): return o
        if isinstance(o, (int, B)): return G(B.w(o))
        raise TypeError(type(o))
    def __add__(s, o): o = G.w(o); return G(s.p + o.p, s.q + o.q)
    __radd__ = __add__
    def __neg__(s): return G(-s.p, -s.q)
    def __sub__(s, o): return s + (-G.w(o))
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        o = G.w(o); return G(s.p*o.p + s.q*o.q*Fr, s.p*o.q + s.q*o.p)
    __rmul__ = __mul__
    def inv(s):
        n = (s.p*s.p - s.q*s.q*Fr).inv()
        return G(s.p*n, -(s.q*n))
    def __truediv__(s, o): return s*G.w(o).inv()
    def __rtruediv__(s, o): return G.w(o)*s.inv()
    def __eq__(s, o):
        o = G.w(o); return s.p == o.p and s.q == o.q
    def __ne__(s, o): return not s.__eq__(o)
    def __pow__(s, n):
        r = G.w(1)
        for _ in range(n): r = r*s
        return r
    def __repr__(s): return "[%r] + y*[%r]" % (s.p, s.q)
I = G(base.I)
nu = G((Rv*Rv - 1)*(Rv + 1)*(Rv + 1)/(Rv*4))
d = G(B.w(0), (Rv*2).inv()) * nu.inv()
