# Symbolic check: H(theta,I) = -phi(theta)*<v,I> on T^3 x R^3, omega = sum dI_j ^ dtheta_j.
# Hamilton's equations (convention iota_X omega = dH): theta' = -dH/dI, I' = dH/dtheta.
# On I = 0: theta' = phi(theta) v and I' = 0, so T^3 x {0} is invariant and carries the reparametrized linear flow.
# Also check that rho = 1/phi is an invariant density: div(rho * phi * v) = 0.
import sympy as sp
th = sp.symbols('t1:4'); I = sp.symbols('I1:4'); v = sp.symbols('v1:4')
phi = sp.Function('phi')(*th)
H = -phi*sum(vi*Ii for vi, Ii in zip(v, I))
thdot = [-sp.diff(H, Ii) for Ii in I]
Idot = [sp.diff(H, t) for t in th]
on0 = {Ii: 0 for Ii in I}
print('theta-dot on I=0:', [sp.simplify(x.subs(on0) - phi*vi) for x, vi in zip(thdot, v)])
print('I-dot on I=0:', [sp.simplify(x.subs(on0)) for x in Idot])
print('div(rho*X) with rho=1/phi:', sp.simplify(sum(sp.diff((1/phi)*phi*vi, t) for vi, t in zip(v, th))))
