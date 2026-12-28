# Check of Castaneda--Rebollo-Perdomo (arXiv:2610.09176) Theorem 1 at (mu, e) = (1/1000, 1/10), the point of their Lemma 3.
#  (1) exact: gamma_1 = {r=1, z=-1/10}, gamma_2 = {r=2, z=-2/5} are invariant circles with angular speed 1 (period 2 pi),
#      and the origin is the only equilibrium (exact solve).
#  (2) Routh--Hurwitz a1 > 0, a3 > 0, a1 a2 - a3 > 0 for DF on the half-plane {y = 0, x >= 0} (rotation symmetry):
#      exact polynomials, then dense grid + local minimisation on |x|, |z| <= 60, plus the sign of the top-degree parts
#      (evidence for all of R^3; the paper's proof is the rigorous part).
#  (3) Floquet multipliers of gamma_1, gamma_2 by numerical integration (gamma_1 saddle, gamma_2 attracting).
import sympy as sp, numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
x, y, z = sp.symbols('x y z', real=True)
mu, e = sp.Rational(1, 1000), sp.Rational(1, 10)
s = x**2 + y**2
R = (s - 5)*(sp.Rational(20, 21) - s) - sp.Rational(400, 21)*z**2
W = 1 + e*(z + s/10)
F = sp.Matrix([mu*x*R - W*y, mu*y*R + W*x, -z - s/10])
X = sp.Matrix([x, y, z])
# (1)
for (r0, z0) in [(1, sp.Rational(-1, 10)), (2, sp.Rational(-2, 5))]:
    th = sp.symbols('th', real=True)
    sub = {x: r0*sp.cos(th), y: r0*sp.sin(th), z: z0}
    Fv = F.subs(sub)
    tang = sp.Matrix([-r0*sp.sin(th), r0*sp.cos(th), 0])
    print(f"gamma r={r0}: F - tangent = {sp.simplify(Fv - tang).T}")
sol = sp.solve(list(F), [x, y, z], dict=True)
print("real equilibria:", [so for so in sol if all(v.is_real for v in so.values())])
# (2)
J = F.jacobian(X).subs(y, 0)
lam = sp.symbols('lam')
cp = sp.Poly(sp.expand((lam*sp.eye(3) - J).det()), lam)
c = cp.all_coeffs(); a1, a2, a3 = [sp.expand(t) for t in c[1:]]
H = sp.expand(a1*a2 - a3)
fns = {n: sp.lambdify((x, z), f, 'numpy') for n, f in [('a1', a1), ('a3', a3), ('a1a2-a3', H)]}
xs = np.linspace(0, 60, 1201); zs = np.linspace(-60, 60, 2401)
XX, ZZ = np.meshgrid(np.concatenate([np.linspace(0, 3, 601), xs]), np.concatenate([np.linspace(-2, 2, 801), zs]))
for n, f in fns.items():
    V = f(XX, ZZ); i = np.unravel_index(np.argmin(V), V.shape)
    res = minimize(lambda p: f(abs(p[0]), p[1]), [XX[i], ZZ[i]], method='Nelder-Mead', options={'xatol': 1e-12, 'fatol': 1e-15, 'maxiter': 20000})
    print(f"{n}: grid min {V.min():.6g} at (x,z)=({XX[i]:.3f},{ZZ[i]:.3f}); refined min {res.fun:.6g} at {np.round(res.x, 5)}")
for n, f in [('a1', a1), ('a3', a3), ('a1a2-a3', H)]:
    P = sp.Poly(f, x, z); dmax = P.total_degree()
    top = sum(cf*x**m[0]*z**m[1] for m, cf in P.terms() if sum(m) == dmax)
    vals = [float(top.subs({x: np.cos(t), z: np.sin(t)})) for t in np.linspace(-np.pi/2, np.pi/2, 721)]
    print(f"{n}: total degree {dmax}, min of top-degree part on the half circle {min(vals):.4g}")
# (3)
f_np = sp.lambdify((x, y, z), F, 'numpy'); J_np = sp.lambdify((x, y, z), F.jacobian(X), 'numpy')
def rhs(t, u):
    p = u[:3]; M = u[3:].reshape(3, 3)
    return np.concatenate([np.array(f_np(*p), dtype=float).ravel(), (np.array(J_np(*p), dtype=float) @ M).ravel()])
for (r0, z0) in [(1, -0.1), (2, -0.4)]:
    u0 = np.concatenate([[r0, 0, z0], np.eye(3).ravel()])
    so = solve_ivp(rhs, [0, 2*np.pi], u0, rtol=1e-12, atol=1e-13)
    end = so.y[:, -1]; mult = np.linalg.eigvals(end[3:].reshape(3, 3))
    print(f"gamma r={r0}: return error {np.linalg.norm(end[:3] - [r0, 0, z0]):.1e}; Floquet multipliers {np.round(np.sort_complex(mult), 6)}")
