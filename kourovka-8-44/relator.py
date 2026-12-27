"""Mennicke's fourth relator maps to 1 in PSL(2,Z[i])/Q_I: modulo Q_I (which contains T_{r+i}), T_r = T_{-i}, and
the matrix T_{-i} S T_{2i} S has trace 0, hence order 2 in PSL(2,Z[i]). Also checks (S T_1)^3 = -I."""
from sympy import Matrix, I, simplify, eye
S = Matrix([[0, -1], [1, 0]]); T = lambda x: Matrix([[1, x], [0, 1]])
M = T(-I) * S * T(2*I) * S
print("T_{-i} S T_{2i} S =", M.tolist(), " trace =", simplify(M.trace()), " square =", (M*M).applyfunc(simplify).tolist())
print("(S T_1)^3 =", ((S*T(1))**3).tolist())
