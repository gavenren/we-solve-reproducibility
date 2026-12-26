"""Explicit non-invertible endomorphism of the Weyl algebra A_3(C), built from the
Alpoge counterexample to the Jacobian conjecture (as written in S. Gao,
arXiv:2608.00222, Section 3.4; see ../jacobian-conjecture/).

phi(x_k) = f_k,  phi(d_i) = D_i := sum_j B_ij d_j  with  B = (J^T)^{-1}.
Checks, exactly in sympy:
  (1) B has polynomial entries (det J is the constant -2);
  (2) D_i(f_k) = delta_ik           -> [phi(d_i), phi(x_k)] = delta_ik;
  (3) [D_i, D_l] = 0 as vector fields -> [phi(d_i), phi(d_l)] = 0;
so phi respects the Weyl relations and extends to an algebra endomorphism of A_3.
phi is not surjective: the centralizer of x_1,x_2,x_3 in A_3 is C[x], so an
automorphism would map C[x] onto the centralizer of f_1,f_2,f_3, which contains
C[x]; hence C[x] = C[f], i.e. F would be a polynomial automorphism, but F has a
3-point fibre over (-1/4,0,0)."""
from sympy import symbols, expand, Matrix, simplify, diff, zeros, Poly
x, y, z = X = symbols('x y z')
f1 = (1 + x*y)**3*z + y**2*(1 + x*y)*(4 + 3*x*y)
f2 = y + 3*x*(1 + x*y)**2*z + 3*x*y**2*(4 + 3*x*y)
f3 = 2*x - 3*x**2*y - x**3*z
F = [f1, f2, f3]
J = Matrix(F).jacobian(X)
print("det J =", expand(J.det()))
B = (J.T).inv().applyfunc(lambda e: expand(simplify(e)))
print("B polynomial entries:", all(e.is_polynomial(*X) for e in B))
def D(i, g):
    return expand(sum(B[i, j]*diff(g, X[j]) for j in range(3)))
ok2 = all(expand(D(i, F[k]) - (1 if i == k else 0)) == 0 for i in range(3) for k in range(3))
print("D_i(f_k) = delta_ik:", ok2)
ok3 = True
for i in range(3):
    for l in range(3):
        for m in range(3):
            c = expand(D(i, B[l, m]) - D(l, B[i, m]))
            if c != 0: ok3 = False
print("[D_i, D_l] = 0:", ok3)
print("max total degree of B entries:", max(Poly(e, *X).total_degree() for e in B if e != 0))
