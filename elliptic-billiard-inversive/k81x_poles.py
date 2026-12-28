# Pole check at Q+ for the elliptic-curve argument: F must have t_0-degree <= 2 and its t_0^2 coefficient C2 must
# vanish when t_{-j} = -t_j (j not 0 mod n), the values at Q+ (Tran 2611.20477, proof of Prop. 7.1).
import sympy as sp
l, d, r, c, k = sp.symbols('l d r c k')
for n in range(3, 13):
    t = sp.symbols('t0:%d' % n); T = lambda i: t[i % n]
    H = sum((T(i-1)+T(i+1))*(T(i)+T(i+2))*(T(i)+T(i+1)) for i in range(n))
    h = lambda i: r - l*(T(i)*T(i+1) - c)/(2*d*r)
    F = sum(h(i)*h(i+1)*(T(i)+T(i+2)) for i in range(n))
    sub = {}
    for j in range(1, n):
        if j < n - j: sub[t[n-j]] = -t[j]
        elif j == n - j: sub[t[j]] = 0
    out = []
    for name, G in (('H', H), ('F813', F)):
        P = sp.Poly(sp.expand(G), t[0]); deg = P.degree()
        C2 = sp.expand(P.coeff_monomial(t[0]**2).subs(sub)) if deg >= 2 else 0
        out.append(f"{name}: deg_t0={deg}, C2(Q+)={C2}")
    print(n, '; '.join(out))
