# k407 (M = f_1): local residue identities.
#  W = sum_i w_i = sum_j e_j/g_j, e_j = |a_j|^2 (R(a_{j+1})/(a_j x a_{j+1}) - R(a_{j-1})/(a_{j-1} x a_j)), R(x,y) = (y,-x).
#  (A) zeros of g_j (t_j^2 = -q): for even N, g_{j+N/2} = (q/t_j^2) g_j vanishes too, so the residue is (e_j - e_{j+N/2})/g_j'.
#      At such a point the involution t_s -> -q/t_{2j-s} has a fixed point: t_{j+1} = -q/t_{j-1}, t_{j+2} = -q/t_{j-2};
#      and t_{j+N/2+s} = q/t_{j+s}. Check e_j = e_{j+N/2} there (reducing modulo t_j^2 + q).
#  (B) zeros of det_i = a_i x a_{i+1} (= t_i + t_{i+1}): fixed points of t_s -> -t_{2i+1-s}, so t_{i+1} = -t_i,
#      t_{i+2} = -t_{i-1}; the numerator of w_i is (|a_i|^2/g_i) R(a_{i+1}) - (|a_{i+1}|^2/g_{i+1}) R(a_i). Check it vanishes.
import sympy as sp
al, be, ga, d, nu = sp.symbols('alpha beta gamma d nu')
c = d**2*nu + 1/nu; q = 1/nu - d**2*nu
def u(x, y): return sp.Matrix([(x*y - c)/(2*d), (x - y)/(2*d)])
def a(x, y, z):
    U, V = u(x, y), u(y, z); return (U + V)/(1 + U.dot(V))
def cr(X, Y): return X[0]*Y[1] - X[1]*Y[0]
def R(X): return sp.Matrix([X[1], -X[0]])
def E(t0, t1, t2, t3, t4):   # t_{j-2..j+2}
    am, a0, ap = a(t0, t1, t2), a(t1, t2, t3), a(t2, t3, t4)
    return a0.dot(a0)*(R(ap)/cr(a0, ap) - R(am)/cr(am, a0))
ej = E(al, be, ga, -q/be, -q/al)
em = E(q/al, q/be, q/ga, -be, -al)
ok = True
for comp in range(2):
    num = sp.numer(sp.together(sp.expand(ej[comp] - em[comp])))
    rem = sp.rem(sp.expand(num*nu**40), ga**2 + q, ga)   # clear nu-denominators, reduce mod gamma^2 + q
    rem = sp.simplify(rem)
    print("(A) component", comp, ": remainder mod (t_j^2+q) =", rem)
    ok &= (rem == 0)
ai = a(be, ga, -ga); ai1 = a(ga, -ga, -be)
diff = sp.simplify(ai - ai1)
print("(B) a_i - a_{i+1} at fixed points of t_s -> -t_{2i+1-s}:", list(diff))
