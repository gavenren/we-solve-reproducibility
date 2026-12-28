# k405 / k407 (M = f_1, even N): local residue identities at the zeros of the denominators, exact in Q(nu, gamma, alpha, beta).
# Model (r = 1): u_i = (1/d)((t_i t_{i+1} - c)/2, (t_i - t_{i+1})/2), c = d^2 nu + 1/nu, q = 1/nu - d^2 nu.
# Write D = d^2. Every quantity below is d^e times a rational function of D (e = 0 or 1), so identities reduce to Q(nu, D, ...).
#  k405: V = sum c_j/h_j, c_j = J(u_{j-1})/(u_{j-1} x u_j) - J(u_{j+1})/(u_j x u_{j+1}), J(x,y) = (-y,x).  At a zero of
#        h_j (t_j t_{j+1} = -q) also h_{j+N/2} = (q/p_j) h_j vanishes; residue (c_j - c_{j+N/2})/h_j'. Fixed point of
#        t_s -> -q/t_{2j+1-s}: (t_{j-1}, t_j, t_{j+1}, t_{j+2}) = (alpha, beta, -q/beta, -q/alpha); t_{j+N/2+s} = q/t_{j+s}.
#        Here D is free (q = 1/nu - D nu).
#  k407 (A): W = sum e_j/g_j; at t_j^2 = -q: fixed point of t_s -> -q/t_{2j-s}; t_{j-2..j+2} = (alpha, beta, gamma, -q/beta,
#        -q/alpha) with gamma^2 = -q, i.e. D = (1 + nu gamma^2)/nu^2. Residue (e_j - e_{j+N/2})/g_j'.
#  k407 (B): at zeros of a_i x a_{i+1}: t_{i-1..i+2} = (beta, gamma, -gamma, -beta); check a_i = a_{i+1} (D free).
from ratfun4 import F, nu, ga, al, be
def setup(D):
    c = D*nu + 1/nu; q = 1/nu - D*nu
    def u(x, y): return ((x*y - c)/2, (x - y)/2)          # = d * u_i
    def dot(X, Y): return X[0]*Y[0] + X[1]*Y[1]
    def cr(X, Y): return X[0]*Y[1] - X[1]*Y[0]
    def a(x, y, z):                                        # = a_i / d   (a_i = (u_{i-1}+u_i)/(1+u_{i-1}.u_i))
        U, V = u(x, y), u(y, z); s = D + dot(U, V)
        return ((U[0] + V[0])/s, (U[1] + V[1])/s)
    return c, q, u, dot, cr, a
ok = True
# ---- k405 at zeros of h_j (D free: use D = gamma as an independent symbol)
D = ga
c, q, u, dot, cr, a = setup(D)
def cvec(t0, t1, t2, t3):  # c_j = d * cvec  (J(u)/cr(u,u) scales as d^{-1}/d^{-2} = d)
    um, u0, up = u(t0, t1), u(t1, t2), u(t2, t3)
    x1 = cr(um, u0); x2 = cr(u0, up)
    return ((-um[1])/x1 + up[1]/x2, um[0]/x1 - up[0]/x2)
cj = cvec(al, be, -q/be, -q/al); cm = cvec(q/al, q/be, -be, -al)
cj2 = cvec(al, be, -q/al, -q/be)
print("k405 control (wrong neighbours) gives equality:", [(cj2[k] - cm[k]).iszero() for k in range(2)])
r405 = [(cj[k] - cm[k]).iszero() for k in range(2)]
print("k405: c_j = c_{j+N/2} at zeros of p_j + q:", r405); ok &= all(r405)
# ---- k407 (B) (D free)
ai = a(be, ga, -ga); ai1 = a(ga, -ga, -be)
rB = [(ai[k] - ai1[k]).iszero() for k in range(2)]
print("k407 (B): a_i = a_{i+1} at zeros of t_i + t_{i+1}:", rB); ok &= all(rB)
# ---- k407 (A): gamma^2 = -q  <=>  D = (1 + nu gamma^2)/nu^2
D = (1 + nu*ga*ga)/(nu*nu)
c, q, u, dot, cr, a = setup(D)
assert (ga*ga + q).iszero()
def Evec(t0, t1, t2, t3, t4):  # e_j / d up to the common factor: e_j = |a_j|^2 (R(a_{j+1})/cr(a_j,a_{j+1}) - R(a_{j-1})/cr(a_{j-1},a_j))
    am, a0, ap = a(t0, t1, t2), a(t1, t2, t3), a(t2, t3, t4)
    n0 = dot(a0, a0); x1 = cr(a0, ap); x2 = cr(am, a0)
    return (n0*(ap[1]/x1 - am[1]/x2), n0*(-ap[0]/x1 + am[0]/x2))
ej = Evec(al, be, ga, -q/be, -q/al); em = Evec(q/al, q/be, q/ga, -be, -al)
rA = [(ej[k] - em[k]).iszero() for k in range(2)]
print("k407 (A): e_j = e_{j+N/2} at zeros of t_j^2 + q:", rA); ok &= all(rA)
# ---- negative control: the same k407 (A) comparison without the involution relation fails
ej2 = Evec(al, be, ga, -q/al, -q/be)
print("control (wrong neighbours) gives equality:", [(ej2[k] - em[k]).iszero() for k in range(2)])
print("ALL OK:", ok)
