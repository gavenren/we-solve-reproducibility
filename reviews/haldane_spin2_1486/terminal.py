# Independent check of the terminal induction in Section 5 of #1486 (Phys12_600.md at 12ab15b).
from sympy import Rational as R, symbols, expand, Poly, sturm, sqrt, simplify, nsimplify
z, v = symbols('z v', positive=True)
P0 = lambda w: (1 + w**2/3) / (1 + w)**2
def A(u, h, j): return (1 + u*h**(2*j-1)) / (1 + u*h**(j-1))**2
def C(u, h, j): return (1 + u*h**(2*j-1)) / (1 + u*h)**j
# triplet choice: u = v, h = v/3
print("A_2(P0(v)) == P0(v^2/3):", simplify(A(v, v/3, 2) - P0(v**2/3)) == 0)
print("C_2 (triplet) == (1+v^4/27)/(1+v^2/3)^2:", simplify(C(v, v/3, 2) - (1 + v**4/27)/(1 + v**2/3)**2) == 0)
for (a, c, t, k) in [(R(61,100), R(60,100), R(135,100), 2), (R(60,100), R(61,100), R(134,100), 1)]:
    f = expand((1 + t*z**k)**2 - (1 + t**2*z**(2*k)/3) * (1 + a*z**k)**4 * (1 + c**2*z**(6-2*k)/3)**2)
    p = Poly(f, z)
    low = min(m[0] for m in p.monoms())
    g = Poly(expand(f / z**k), z)
    coeffs = g.all_coeffs()[::-1]  # ascending
    pos_high = [i for i, cf in enumerate(coeffs) if i >= 1 and cf > 0]
    print(f"(a,c,t,k)=({a},{c},{t},{k}): lowest degree {low}; f/z^k constant term {coeffs[0]}; "
          f"positive coefficients above the constant: {pos_high}; value at z=1/10: {g.eval(R(1,10))} (>0: {g.eval(R(1,10)) > 0})")
    # f/z^k = c0 - (nonneg poly) is decreasing on z>0, so positivity at 1/10 gives positivity on (0, 1/10].
    print("   real roots of f/z^k in (0, 1/10]:", g.count_roots(0, R(1,10)) - (1 if g.eval(0) == 0 else 0))
print("recurrence: 1.35^2/3 =", R(135,100)**2/3, "<= 0.61:", R(135,100)**2/3 <= R(61,100),
      "; 1.34^2/3 =", R(134,100)**2/3, "<= 0.60:", R(134,100)**2/3 <= R(60,100))
print("coefficient at 2k for k=2: (2/3)t^2 - 6a^2 =", R(2,3)*R(135,100)**2 - 6*R(61,100)**2)
print("coefficient at 2k for k=1: (2/3)t^2 - 6a^2 =", R(2,3)*R(134,100)**2 - 6*R(60,100)**2)
