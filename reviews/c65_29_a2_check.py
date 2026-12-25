"""Checks for ECON-C65-29-A2: the literal counterexample g(y,z)=sqrt|y|+|z|^2+3 sin|z|, xi=0,
Y^a_t = ((a-t)^+)^2/4, Z=0, and the z-growth/nonconvexity claims (sympy + quadrature)."""
import sympy as sp, random, math
t, s, a, T, r = sp.symbols('t s a T r', nonnegative=True)
Y = (a - t)**2/4
print("BSDE on t<a: Y_t - int_t^a sqrt(Y_s) ds =", sp.simplify(Y - sp.integrate((a - s)/2, (s, t, a))))
print("radial second derivative of r^2+3 sin r:", sp.diff(r**2 + 3*sp.sin(r), r, 2),
      "at pi/2:", sp.diff(r**2 + 3*sp.sin(r), r, 2).subs(r, sp.pi/2), "at 3pi/2:", sp.diff(r**2 + 3*sp.sin(r), r, 2).subs(r, 3*sp.pi/2))
random.seed(29); worst = 0
for _ in range(200000):
    z = [random.uniform(-20, 20) for _ in range(3)]; w = [random.uniform(-20, 20) for _ in range(3)]
    nz = math.sqrt(sum(x*x for x in z)); nw = math.sqrt(sum(x*x for x in w)); dz = math.sqrt(sum((x-y)**2 for x, y in zip(z, w)))
    lhs = abs(nz**2 + 3*math.sin(nz) - nw**2 - 3*math.sin(nw)); rhs = 3*(1 + nz + nw)*dz
    worst = max(worst, lhs/rhs if rhs else 0)
print("max ratio |g(y,z)-g(y,z')| / (3(1+|z|+|z'|)|z-z'|) over 200000 random pairs in R^3:", round(worst, 4))
