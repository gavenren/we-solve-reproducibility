# Shapiro Conjecture 12 (arXiv 1503.05295; KTV Conjecture 1.5): for real p of even degree n,
#   Z_R[(n-1)p'^2 - n p p''] + Z_R(p) > 0.
# Counterexamples: degree 2 (discriminant identity) and KTV 2406.00686 Prop 2.11, p = x^(2m)/(2m) + x^2/2 + 1.
import sympy as sp
x, a, b, c = sp.symbols('x a b c')
p = a*x**2 + b*x + c
print("degree 2: H =", sp.factor(sp.expand(p.diff(x)**2 - 2*p*p.diff(x, 2))), "(= discriminant; negative iff p has no real zero)")
q = x**2 + 1
print("x^2+1: Z_R(p) =", sp.Poly(q, x).count_roots(), " H =", sp.expand(q.diff(x)**2 - 2*q*q.diff(x, 2)))
for m in range(2, 13):
    p = x**(2*m)/(2*m) + x**2/2 + 1; n = 2*m
    H = sp.expand((n - 1)*sp.diff(p, x)**2 - n*p*sp.diff(p, x, 2))
    ref = x**(2*m)*(2*m**2 - 5*m + 3) + 2*m*(2*m - 1)*x**(2*m - 2) - (m - 1)*x**2 + 2*m   # KTV (3.21) = -H
    print(f"deg {n}: Z_R(p) = {sp.Poly(p, x).count_roots()}, Z_R(H) = {sp.Poly(H, x).count_roots()}, -H equals (3.21): {sp.expand(H + ref) == 0}")
