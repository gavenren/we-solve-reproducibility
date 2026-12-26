# A non-invertible endomorphism of the Weyl algebra A_3(C)

`check.py` builds an endomorphism phi of A_3(C) from the Alpöge polynomial map
F = (f1, f2, f3) (as written in S. Gao, arXiv:2608.00222, §3.4; see
`../jacobian-conjecture/`). F has Jacobian determinant -2 and a 3-point fibre, so it
is not an automorphism of C^3.

phi(x_k) = f_k and phi(d_i) = D_i = sum_j B_ij d_j, where B = (J^T)^{-1} is a polynomial
matrix. The script checks exactly, in sympy, that D_i(f_k) = delta_ik and that the vector
fields D_i commute. So phi respects the Weyl relations. Output: `out.txt`.

phi is not an automorphism. The centralizer of x_1, x_2, x_3 in A_3 is C[x]. An
automorphism would carry C[x] onto the centralizer of f_1, f_2, f_3, which contains C[x].
That would force C[x] = C[f], i.e. F would be invertible, which is false.

This is the classical implication Dixmier(n) => Jacobian(n) made explicit.

Run: `python3 check.py` (sympy; about a minute).
