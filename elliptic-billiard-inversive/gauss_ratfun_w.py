# Exact field Q(i)(d, nu) on top of python-flint fmpz_mpoly: element = (a + b*i)/D, a,b,D in Z[d,nu], D real.
import flint
ctx = flint.fmpz_mpoly_ctx.get(('w', 'z'), 'lex')
D_, NU_ = ctx.gens()
Z0 = ctx.from_dict({}); Z1 = ctx.from_dict({(0, 0): 1})
class G:
    __slots__ = ('a', 'b', 'D')
    def __init__(s, a, b=None, D=None, red=True):
        s.a = a; s.b = Z0 if b is None else b; s.D = Z1 if D is None else D
        if red: s._red()
    def _red(s):
        if s.a == 0 and s.b == 0: s.D = Z1; return
        g = s.D.gcd(s.a); g = g.gcd(s.b) if s.b != 0 else g
        if g != 1:
            s.a = s.a // g; s.b = s.b // g; s.D = s.D // g   # exact
        # normalise sign of D by leading coefficient
        lc = s.D.leading_coefficient()
        if lc < 0: s.a = -s.a; s.b = -s.b; s.D = -s.D
    @staticmethod
    def w(o):
        if isinstance(o, G): return o
        if isinstance(o, int): return G(ctx.from_dict({(0, 0): o}) if o else Z0, red=False)
        raise TypeError(type(o))
    def __add__(s, o):
        o = G.w(o)
        if s.D == o.D: return G(s.a + o.a, s.b + o.b, s.D)
        return G(s.a*o.D + o.a*s.D, s.b*o.D + o.b*s.D, s.D*o.D)
    __radd__ = __add__
    def __neg__(s): return G(-s.a, -s.b, s.D, red=False)
    def __sub__(s, o): return s + (-G.w(o))
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o):
        o = G.w(o)
        return G(s.a*o.a - s.b*o.b, s.a*o.b + s.b*o.a, s.D*o.D)
    __rmul__ = __mul__
    def inv(s):
        n = s.a*s.a + s.b*s.b
        return G(s.D*s.a, -(s.D*s.b), n)
    def __truediv__(s, o): return s*G.w(o).inv()
    def __rtruediv__(s, o): return G.w(o)*s.inv()
    def __pow__(s, n):
        r = G.w(1)
        for _ in range(n): r = r*s
        return r
    def __eq__(s, o):
        o = G.w(o); return (s - o).a == 0 and (s - o).b == 0
    def __ne__(s, o): return not s.__eq__(o)
    def __repr__(s): return "((%s) + i*(%s))/(%s)" % (s.a, s.b, s.D)
import os
W_ = G(D_, red=False); I = G(Z0, Z1, red=False)
_P = os.environ.get('LOCUS', 'A6')
one_ = G.w(1)
if _P == 'A6':      # N = 6 elliptic component: nu = s^2 - 1, d^2 nu^2 = s(2 - s), s = 2/(1+w^2)
    s_ = G.w(2)/(W_*W_ + 1); r_ = W_*2/(W_*W_ + 1); nu = s_*s_ - 1; d = r_/nu
elif _P == 'A4':    # N = 4: d^2 nu^2 = nu + 1: nu = s^2 - 1, d nu = s, s = w
    nu = W_*W_ - 1; d = W_/nu
elif _P == 'B4':    # N = 4: d^2 nu^2 = 1 - nu: nu = 1 - s^2, d nu = s
    nu = 1 - W_*W_; d = W_/nu
