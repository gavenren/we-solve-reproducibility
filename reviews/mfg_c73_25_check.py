"""Symbolic and numerical checks for ECON-C73-25-A3 (uncorrected noisy MFG, nonminimizing limit).

Checks the explicit algebra of the manuscript:
 1. flat coordinates: U.dm = P.dy and sum_i m_i H_i(U) = |P|^2/2 in the chamber U1>U2>U3;
 2. the deterministic forward equation in flat coordinates, ydot = -P + eta R(y) (penalty eta*psi);
 3. the costate equation Pdot = eta D(y) P from Udot_i = H_i - Q_i;
 4. Ito drifts of y_k: -eps K_kk / y_k;
 5. the energy identity for V = sum m_i U_i^2 (generator algebra, pointwise in (U, DU));
 6. the values R_h(y*), determinant 25u^2/8, the jets h(0), the matrix M_h(y*) and omega_0;
 7. the 2x2 identity A^T J + J D = C + k J and the drift of Q = X^T N v and E = X^T C X / 2;
 8. the action gap -|w|^2/2 of the competitor;
 9. numerically: the backward deterministic eta-system has a reference from y0 with
    terminal shift O(eta^2) after solving Z_delta(a) = 0 at a small delta.
"""
import sympy as sp
import numpy as np

m1, m2, U1, U2, U3, eta, eps = sp.symbols('m1 m2 U1 U2 U3 eta epsilon', real=True)
m3 = 1 - m1 - m2
y1 = sp.sqrt(2*m1); y2 = sp.sqrt(2*m1 + 4*m2)
P1 = y1*(U1 - (U2+U3)/2); P2 = y2/2*(U2 - U3)
U = [U1, U2, U3]; m = [m1, m2, m3]
pos = lambda e: e  # inside chamber U1>U2>U3 all listed differences are positive
a = {(0,1): U1-U2, (0,2): U1-U3, (1,2): U2-U3}
def A(i, j): return a.get((i, j), 0)
H = [sp.Rational(1,2)*sum(A(i,j)**2 for j in range(3) if j != i) for i in range(3)]
Hbar = sum(m[i]*H[i] for i in range(3))
print("1. Hbar - |P|^2/2 =", sp.simplify(Hbar - (P1**2 + P2**2)/2))
# U.dm = P.dy: compare coefficients of dm1, dm2 (tangent)
lhs = [U1-U3, U2-U3]
rhs = [sp.simplify(P1*sp.diff(y1, v) + P2*sp.diff(y2, v)) for v in (m1, m2)]
print("   U.dm - P.dy coefficients:", [sp.simplify(l - r) for l, r in zip(lhs, rhs)])

# 2. forward equation with penalty eta*psi
psi = sp.Function('psi')
ps = [psi(m1), psi(m2), psi(m3)]; Psi = sum(ps)
r = [eta*ps[i] - m[i]*eta*Psi for i in range(3)]
b = [sum(m[j]*A(j,i) - m[i]*A(i,j) for j in range(3) if j != i) + r[i] for i in range(3)]
y1d = sum(sp.diff(y1, v)*b[k] for k, v in enumerate((m1, m2)))
y2d = sum(sp.diff(y2, v)*b[k] for k, v in enumerate((m1, m2)))
R1 = ps[0]/y1 - Psi/2*y1; R2 = (2*ps[1] + ps[0])/y2 - Psi/2*y2
print("2. ydot1 - (-P1+eta R1) =", sp.simplify(y1d - (-P1 + eta*R1)),
      "; ydot2 - (-P2+eta R2) =", sp.simplify(y2d - (-P2 + eta*R2)))

# 3. costate: Udot_i = H_i - Q_i along characteristics, Q_i = sum_j eta psi_j (U_j - U_i)
Q = [sum(eta*ps[j]*(U[j]-U[i]) for j in range(3)) for i in range(3)]
Ud = [H[i] - Q[i] for i in range(3)]
def tdiff(expr):
    return (sum(sp.diff(expr, v)*b[k] for k, v in enumerate((m1, m2)))
            + sum(sp.diff(expr, U[i])*Ud[i] for i in range(3)))
D1 = Psi + R1/y1; D2 = Psi + R2/y2
print("3. Pdot1 - eta D11 P1 =", sp.simplify(tdiff(P1) - eta*D1*P1),
      "; Pdot2 - eta D22 P2 =", sp.simplify(tdiff(P2) - eta*D2*P2))

# 4. Ito drift: generator eps*A_m:D^2 on y_k (tangent coordinates m1, m2)
Am = sp.Matrix([[m1*(1-m1), -m1*m2], [-m1*m2, m2*(1-m2)]])
for name, yk in (("y1", y1), ("y2", y2)):
    g = sp.Matrix([sp.diff(yk, m1), sp.diff(yk, m2)])
    Hs = sp.hessian(yk, (m1, m2))
    ito = eps*sum(Am[i, j]*Hs[i, j] for i in range(2) for j in range(2))
    K = (g.T*Am*g)[0]
    print(f"4. Ito drift of {name} + eps K/y =", sp.simplify(ito + eps*K/yk))

# 5. energy identity: pointwise algebra with U_i and gradients DU_i as free symbols
#    L V = sum b_i U_i^2 + m_i (2 U_i L U_i + 2 eps Gamma_i) + 4 eps U_i m_i z_i, with
#    L U_i = H_i - Q_i - 2 eps z_i.  Claim: = 2 eps sum m_i Gamma_i - sum m_i U_j a_ij^2 + Rcal.
z = sp.symbols('z0:3'); G = sp.symbols('G0:3')
phi = [eta*p for p in ps]
LU = [H[i] - Q[i] - 2*eps*z[i] for i in range(3)]
LV = sum(b[i]*U[i]**2 + m[i]*(2*U[i]*LU[i] + 2*eps*G[i]) + 4*eps*U[i]*m[i]*z[i] for i in range(3))
Rcal = sum(phi[j]*sum(m[i]*(U[j]-U[i])**2 for i in range(3)) for j in range(3))
claim = 2*eps*sum(m[i]*G[i] for i in range(3)) - sum(m[i]*U[j]*A(i,j)**2 for i in range(3) for j in range(3) if j != i) + Rcal
print("5. energy identity residual:", sp.simplify(sp.expand(LV - claim)))

# 6. explicit values
d, h1, h2, d1, d2, s = sp.symbols('delta h1 h2 d1 d2 s', real=True)
u = sp.sqrt(sp.Rational(2, 5))
Y1, Y2 = sp.symbols('Y1 Y2', positive=True)
M1 = Y1**2/2; M2 = (Y2**2 - Y1**2)/4; M3 = 1 - (Y1**2 + Y2**2)/4
def hfun(x, which):
    # local linear jets near 1/5 and 3/10; zero near 1/2
    if which == 1: return h1 + d1*(x - sp.Rational(1, 5))
    if which == 2: return h2 + d2*(x - sp.Rational(3, 10))
    return 0
# at y* = (u, 2u): m* = (1/5, 3/10, 1/2); m1 near 1/5 uses jet 1, m2 near 3/10 uses jet 2
pp = [M1 + d*hfun(M1, 1), M2 + d*hfun(M2, 2), M3]
PS = sum(pp)
RR1 = pp[0]/Y1 - PS/2*Y1; RR2 = (2*pp[1] + pp[0])/Y2 - PS/2*Y2
DD = sp.diag(PS + RR1/Y1, PS + RR2/Y2)
ys = {Y1: u, Y2: 2*u}
print("6. m* =", [sp.nsimplify(e.subs(ys)) for e in (M1, M2, M3)])
Rh = [sp.simplify(sp.diff(e, d).subs(ys)) for e in (RR1, RR2)]
print("   R_h1/u =", sp.simplify(Rh[0]/u), " ; R_h2/(2u) =", sp.simplify(Rh[1]/(2*u)))
Mat = sp.Matrix([[sp.diff(Rh[0], h1), sp.diff(Rh[0], h2)], [sp.diff(Rh[1], h1), sp.diff(Rh[1], h2)]])
print("   det(values->drift) =", sp.simplify(Mat.det()), " vs 25u^2/8 =", sp.simplify(25*u**2/8))
sol = sp.solve([Rh[0] + sp.Rational(1, 2), Rh[1] + sp.Rational(1, 2)], [h1, h2])
print("   h(0) =", {k: sp.nsimplify(sp.simplify(v*u)) for k, v in sol.items()}, "(times 1/u); claimed -8/25, -7/25")
DR = sp.Matrix([[sp.diff(RR1, Y1), sp.diff(RR1, Y2)], [sp.diff(RR2, Y1), sp.diff(RR2, Y2)]])
Mh = (sp.diff(DD, d) - sp.diff(DR, d)).subs(ys)
Mh0 = sp.simplify(Mh.subs({d1: -5/(7*u), d2: -1/(7*u)}).subs(sol))
print("   M_h(y*)*u =", sp.simplify(Mh0*u), " claimed [[-113/70,-1/35],[1/35,-113/70]]")
print("   DR at delta=0:", sp.simplify(DR.subs(d, 0).subs(ys)), " D at delta=0:", sp.simplify(DD.subs(d, 0).subs(ys)))

# 7. 2x2 identity and Q, E drifts
a11, a12, a21, a22, e11, e12, e21, e22, lam = sp.symbols('a11 a12 a21 a22 e11 e12 e21 e22 lambda')
Am2 = sp.Matrix([[a11, a12], [a21, a22]]); Dm2 = sp.Matrix([[e11, e12], [e21, e22]])
J = sp.Matrix([[0, 1], [-1, 0]]); I2 = sp.eye(2)
B = Dm2 - Am2; C = J*(B - B.trace()/2*I2); k = Dm2.trace() - B.trace()/2
print("7. A^T J + J D - C - kJ =", sp.simplify(Am2.T*J + J*Dm2 - C - k*J))
print("   C symmetric:", sp.simplify(C - C.T) == sp.zeros(2))
X = sp.Matrix(sp.symbols('x1 x2')); v = sp.Matrix(sp.symbols('v1 v2'))
N = J + eta*lam*I2
Xd = -v + eta*Am2*X; vd = eta*Dm2*v
Qd = (Xd.T*N*v + X.T*N*vd)[0]; Qv = (X.T*N*v)[0]
claimQ = (eta*X.T*C*v)[0] - eta*lam*(v.T*v)[0] + (eta**2*lam*X.T*(Am2.T + Dm2 - k*I2)*v)[0]
print("   dQ - eta k Q - claim =", sp.simplify(sp.expand(Qd - eta*k*Qv - claimQ)))
Ed = (X.T*C*Xd)[0]
print("   dE - claim =", sp.simplify(sp.expand(Ed - ((-X.T*C*v)[0] + eta*(X.T*C*Am2*X)[0]))))

# 8. action gap
w1, w2, Pa, Pb = sp.symbols('w1 w2 Pa Pb')
w = sp.Matrix([w1, w2]); Ps_ = sp.Matrix([Pa, Pb])
gap = ((Ps_-w).T*(Ps_-w))[0]/2 + (Ps_.T*w)[0] - (w.T*w)[0] - (Ps_.T*Ps_)[0]/2
print("8. action gap =", sp.simplify(gap))

# 9. deterministic reference: solve Z_delta(a)=0 at delta=0.05, then shoot the backward eta-system
from scipy.integrate import solve_ivp, quad
from scipy.optimize import fsolve
uu = float(u); dl = 0.05
ystar = np.array([uu, 2*uu]); p = np.array([1.0, 1.0]); Pst = dl*p; y0 = ystar + dl*p
D1v, D2v = -5/(7*uu), -1/(7*uu)
def psi_num(x, hv):
    # profile s + delta*h_a(s) on the region visited (jets near 1/5 and 3/10; zero near 1/2)
    out = x.copy()
    out[0] += dl*(hv[0] + D1v*(x[0] - 0.2))
    out[1] += dl*(hv[1] + D2v*(x[1] - 0.3))
    return out
def RD(y, hv):
    Mv = np.array([y[0]**2/2, (y[1]**2 - y[0]**2)/4, 1 - (y[0]**2 + y[1]**2)/4])
    pv = psi_num(Mv, hv); Ps = pv.sum()
    R = np.array([pv[0]/y[0] - Ps/2*y[0], (2*pv[1] + pv[0])/y[1] - Ps/2*y[1]])
    return R, np.array([Ps + R[0]/y[0], Ps + R[1]/y[1]])
def Z(hv):
    f = lambda s_, k: (RD(ystar + s_*dl*p, hv)[0][k] + (1 - s_)*RD(ystar + s_*dl*p, hv)[1][k]*dl*p[k])
    return [-quad(f, 0, 1, args=(k,), epsabs=1e-13)[0] for k in range(2)]
hv = fsolve(Z, [-8/(25*uu), -7/(25*uu)], xtol=1e-14)
print("9. delta=0.05: h(delta)*u =", hv*uu, " residual Z =", Z(hv))
def shoot(zv, et):
    Pend = Pst - 2*(zv - ystar)          # grad of G~ = P*.(y-y*) - |y-y*|^2 near y*
    def rhs(t, st):
        y = st[:2]; P = st[2:]; R, D = RD(y, hv)
        return np.concatenate([-P + et*R, et*D*P])
    sol = solve_ivp(rhs, [1, 0], np.concatenate([zv, Pend]), rtol=1e-12, atol=1e-14)
    return sol.y[:2, -1] - y0
for et in [4e-2, 2e-2, 1e-2, 5e-3]:
    zv = fsolve(lambda zz: shoot(zz, et), ystar, xtol=1e-14)
    print(f"   eta={et}: |terminal shift| = {np.linalg.norm(zv - ystar):.3e}, ratio to eta^2 = {np.linalg.norm(zv - ystar)/et**2:.4f}")
# 10. frozen matrices at delta=0.05: C ~ delta/(35u) I, k/2 C - Sym(CA) > 0
hstep = 1e-6
Rf = lambda y: RD(y, hv)[0]
Aj = np.column_stack([(Rf(ystar + hstep*e) - Rf(ystar - hstep*e))/(2*hstep) for e in np.eye(2)])
Dj = np.diag(RD(ystar, hv)[1]); Bj = Dj - Aj; Jm = np.array([[0, 1], [-1, 0]])
Cj = Jm @ (Bj - np.trace(Bj)/2*np.eye(2)); kj = np.trace(Dj) - np.trace(Bj)/2
bulk = kj/2*Cj - (Cj @ Aj + (Cj @ Aj).T)/2
print("10. C =", Cj.round(6).tolist(), " delta/(35u) =", round(dl/(35*uu), 6),
      " eig(k/2 C - Sym(CA)) =", np.linalg.eigvalsh(bulk).round(6).tolist())
