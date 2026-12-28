# Exact checks for B. Shapiro's Conjecture 11 (arXiv 1503.05295), i.e. KTV Conjecture 1.4:
#   Z_R[(n-1)p'^2 - n p p''] <= Z_C(p) for real p of degree n with simple real zeros.
# Counterexamples of Tyaglov-Atia (JMAA 2020, Thm C) and Katkova-Tyaglov-Vishnyakova (2406.00686, Prop 2.1).
import sympy as sp
x, a = sp.symbols('x a')
def H(p):
    p = sp.Poly(p, x); n = p.degree()
    return sp.Poly((n - 1) * p.diff(x)**2 - n * p * p.diff(x).diff(x), x)
def report(p, label):
    p = sp.Poly(sp.expand(p), x); n = p.degree()
    assert sp.gcd(p, p.diff(x)).degree() == 0          # all zeros simple
    zc = n - len(sp.real_roots(p))
    q = H(p); rr = sp.real_roots(q)
    print(f"{label}: n={n}, Z_C(p)={zc}, real zeros of H with multiplicity={len(rr)}, distinct={len(set(rr))}, H factors as {sp.factor(q.as_expr())}")
    return zc, len(rr), len(set(rr))
# Theorem C, symbolic in a: (4/3) H = [(a-1)x - a(a+1)]^2 [(a+1)x + a(a-1)]^2
p = (x**2 + a**2) * (x + a**2) * (x - 1)
# (4/3) H_{3/4}[p] = p'^2 - (4/3) p p'' = (1/3)(3p'^2 - 4pp'')
lhs = sp.expand(sp.Rational(1, 3) * (3 * sp.diff(p, x)**2 - 4 * p * sp.diff(p, x, 2)))
rhs = sp.expand(((a - 1) * x - a * (a + 1))**2 * ((a + 1) * x + a * (a - 1))**2)
print("Theorem C identity holds symbolically:", sp.simplify(lhs - rhs) == 0)
for av in [2, 3, sp.Rational(1, 2), 5]:
    report((x**2 + av**2) * (x + av**2) * (x - 1), f"Thm C a={av}")
# Prop 2.1: H = -4n(n-1)(x-1)^(n-2)(x+1)^(n-2)
for n in range(5, 13):
    p = sp.expand((x - 1)**n + (x + 1)**n)
    q = H(p)
    # our H is n * H_{(n-1)/n} in KTV notation
    ok = sp.expand(q.as_expr() / n + 4 * n * (n - 1) * (x - 1)**(n - 2) * (x + 1)**(n - 2)) == 0
    zc, zm, zd = report(p, f"Prop 2.1 n={n}")
    print("   formula (3.19) exact:", ok, "| violation with multiplicity:", zm > zc, "| with distinct zeros:", zd > zc)
