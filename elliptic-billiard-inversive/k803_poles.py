# k803, odd N: F = sum_i N_i / (t_i t_{i+1}) (times 1/(4 mu^2)) has no poles on Tran's curve.
# At Q+ (t_0 = oo, t_{-j} = -t_j) the coefficient of t_0 must vanish; at a zero of t_0 (t_{-j} = -t_j there too)
# the coefficient of 1/t_0 must vanish. Other t_j are finite and nonzero at both points for odd N (see the report).
import sympy as sp
m, l, d, r, c, w = sp.symbols('mu l d r c w')
for n in (3, 5, 7, 9, 11):
    t = list(sp.symbols('t0:%d' % n)); T = lambda i: t[i % n]
    h = lambda i: r - l*(T(i)*T(i+1) - c)/(2*d*r)
    F = sum((((1+m**2)*T(i)+(1-m**2)*T(i-1))*((1+m**2)*T(i+1)+(1-m**2)*T(i+2)) - 4*h(i-1)*h(i+1))/(T(i)*T(i+1)) for i in range(n))
    sub = {t[n-j]: -t[j] for j in range(1, (n+1)//2)}
    # pole at t0 = oo: F(1/w) * w -> coefficient at w^0 (i.e. leading growth ~ t0) must vanish
    Fw = sp.together(F.subs(t[0], 1/w))
    lead = sp.limit(sp.simplify(Fw*w).subs(sub), w, 0) if n <= 5 else None
    num, den = sp.fraction(sp.together(F))
    Pn = sp.Poly(sp.expand(num), t[0]); Pd = sp.Poly(sp.expand(den), t[0])
    degdiff = Pn.degree() - Pd.degree()
    topc = sp.simplify((Pn.LC()/Pd.LC()).subs(sub)) if degdiff == 1 else 0
    # residue at t0 = 0: F = A/t0 + ...; A = lim t0*F
    A = sp.simplify(sp.limit(sp.together(F*t[0]), t[0], 0).subs(sub))
    print(n, "deg excess at oo:", degdiff, "coef of t0 at Q+ after sub:", topc, "| residue at zero after sub:", A)
