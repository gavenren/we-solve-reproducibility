# Minimal exact rational-function field Q(nu, gamma, alpha, beta) on python-flint fmpz_mpoly (for the k405/k407 identities).
import flint
ctx = flint.fmpz_mpoly_ctx.get(('nu', 'gamma', 'alpha', 'beta'), 'lex')
gens = ctx.gens()
ONE = ctx.from_dict({(0, 0, 0, 0): 1}); ZERO = ctx.from_dict({})
class F:
    __slots__ = ('n', 'd')
    def __init__(s, n, d=None, red=True):
        s.n = n; s.d = ONE if d is None else d
        if red:
            if s.n == 0: s.d = ONE
            else:
                g = s.n.gcd(s.d)
                if g != 1: s.n = s.n // g; s.d = s.d // g
                if s.d.leading_coefficient() < 0: s.n = -s.n; s.d = -s.d
    @staticmethod
    def w(o):
        if isinstance(o, F): return o
        return F(ctx.from_dict({(0, 0, 0, 0): o}) if o else ZERO, red=False)
    def __add__(s, o): o = F.w(o); return F(s.n*o.d + o.n*s.d, s.d*o.d)
    __radd__ = __add__
    def __neg__(s): return F(-s.n, s.d, red=False)
    def __sub__(s, o): return s + (-F.w(o))
    def __rsub__(s, o): return (-s) + o
    def __mul__(s, o): o = F.w(o); return F(s.n*o.n, s.d*o.d)
    __rmul__ = __mul__
    def __truediv__(s, o): o = F.w(o); return F(s.n*o.d, s.d*o.n)
    def __rtruediv__(s, o): return F.w(o)/s
    def iszero(s): return s.n == 0
nu, ga, al, be = [F(g_, red=False) for g_ in gens]
