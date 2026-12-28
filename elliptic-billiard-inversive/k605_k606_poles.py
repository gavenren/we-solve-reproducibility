# Pole condition at Q+ (t_0-degree <= 2, t_0^2 coefficient vanishes under t_{-j} -> -t_j) for the focal pedal areas:
# G_A = sum (t_i+t_{i+1})(a0 p_i - b0)  [pedal of P],  G_A' = sum (a0 p_i - b0)(t_{i+1}+t_{i+2}) + (a0 p_{i+1} - b0)(t_i+t_{i+1})  [pedal of P'].
import sympy as sp
a0, b0 = sp.symbols('a0 b0')
for n in range(3, 13):
    t = sp.symbols('t0:%d' % n); T = lambda i: t[i % n]; pp = lambda i: T(i)*T(i+1)
    GA = sum((T(i)+T(i+1))*(a0*pp(i)-b0) for i in range(n))
    GAp = sum((a0*pp(i)-b0)*(T(i+1)+T(i+2)) + (a0*pp(i+1)-b0)*(T(i)+T(i+1)) for i in range(n))
    sub = {}
    for j in range(1, n):
        if j < n-j: sub[t[n-j]] = -t[j]
        elif j == n-j: sub[t[j]] = 0
    out = []
    for name, G in (('G_A', GA), ("G_A'", GAp)):
        P = sp.Poly(sp.expand(G), t[0]); deg = P.degree()
        C2 = sp.expand(P.coeff_monomial(t[0]**2).subs(sub)) if deg >= 2 else 0
        odd = sp.expand(G.subs({x: -x for x in t}, simultaneous=True) + G.subs(b0, -b0)) if False else None
        out.append(f"{name}: deg_t0={deg}, C2(Q+)={C2}")
    print(n, '; '.join(out))
