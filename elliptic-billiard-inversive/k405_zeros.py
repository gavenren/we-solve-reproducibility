# k405 (M = f_1): residue of V = sum v_i at a zero Z of p_j + q (h_j = nu (p_j + q)/2).
# V = sum_j c_j / h_j with c_j = J(u_{j-1})/(u_{j-1} x u_j) - J(u_{j+1})/(u_j x u_{j+1})... (see below), J(x,y) = (-y, x).
# For even N, h_{j+N/2} = (q/p_j) h_j also vanishes at Z, and no other h does (#1506). At Z the involution
# t_s -> -q/t_{2j+1-s} has a fixed point, so t_{j+1} = -q/t_j, t_{j+2} = -q/t_{j-1}; with t_{j+N/2+s} = q/t_{j+s},
# the residue is (c_j - c_{j+N/2})/h_j'(Z) (since p_j/q = -1 at Z). We check c_j = c_{j+N/2} there, symbolically.
import sympy as sp
a, b, d, nu = sp.symbols('a b d nu')
c = d**2*nu + 1/nu; q = 1/nu - d**2*nu
def u(x, y): return sp.Matrix([(x*y - c)/(2*d), (x - y)/(2*d)])
def cr(U, W): return U[0]*W[1] - U[1]*W[0]
def cvec(t0, t1, t2, t3):   # (t_{j-1}, t_j, t_{j+1}, t_{j+2})
    um, u0, up = u(t0, t1), u(t1, t2), u(t2, t3)
    return sp.Matrix([-um[1], um[0]])/cr(um, u0) + sp.Matrix([up[1], -up[0]])/cr(u0, up)
cj = cvec(a, b, -q/b, -q/a)
cm = cvec(q/a, q/b, -b, -a)
diff = sp.simplify(sp.together(cj - cm))
print("c_j - c_{j+N/2} at Z (no curve relation used):", list(diff))
