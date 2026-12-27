# 40-digit recomputation of k815 / k816 under the We-Solve record definitions, with the exact centre O_p.
# Records: A^dag_{j,ped} = signed area of the pedal polygon of P_j^dag = I_{f_j}(P) w.r.t. f_j;
#          polar = antipedal of P_j^dag w.r.t. f_j; its sides envelope the circle with centre O_p and radius a/b^2,
#          O_p = f_1 - (c/b^2, 0) for f_1 = (-c, 0)  (the reciprocal of E about its focus; checked below);
#          dual = inversion of the polar about O_p with unit radius.
# Also the alternative reading suggested by the source's remark "the dual is the inverse of the pedal":
#          A^inv_ped = area of I_{f_j}(pedal polygon of P w.r.t. f_j).
import sys; sys.path.insert(0, '/home/user/we-solve-reproducibility/elliptic-billiard-k117-k118')
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import check as C
from mpmath import mp, mpf, sqrt, matrix, lu_solve, nstr
mp.dps = 40
def sub(u, v): return (u[0]-v[0], u[1]-v[1])
def dot(u, v): return u[0]*v[0] + u[1]*v[1]
def area(W): n = len(W); return sum(W[i][0]*W[(i+1)%n][1] - W[(i+1)%n][0]*W[i][1] for i in range(n))/2
def inv(X, F): d = sub(X, F); r2 = dot(d, d); return (F[0] + d[0]/r2, F[1] + d[1]/r2)
def foot(F, U, V): d = sub(V, U); t = dot(sub(F, U), d)/dot(d, d); return (U[0] + t*d[0], U[1] + t*d[1])
def meet(p1, d1, p2, d2):
    det = d1[0]*(-d2[1]) - (-d2[0])*d1[1]; rx, ry = p2[0]-p1[0], p2[1]-p1[1]
    t = (rx*(-d2[1]) - (-d2[0])*ry)/det; return (p1[0] + t*d1[0], p1[1] + t*d1[1])
def antiped(W, F):
    n = len(W); out = []
    for i in range(n):
        U, V = W[i], W[(i+1)%n]; du, dv = sub(U, F), sub(V, F)
        out.append(meet(U, (-du[1], du[0]), V, (-dv[1], dv[0])))
    return out
def pedal(W, F): n = len(W); return [foot(F, W[i], W[(i+1)%n]) for i in range(n)]
a, b = mpf('1.5'), mpf(1); c = sqrt(a*a - b*b); f1 = (-c, mpf(0)); Op = (-c - c/b**2, mpf(0)); rp = a/b**2
print(f"a={a}, b={b}; focus f1; O_p = {nstr(Op[0], 12)}, r_p = {nstr(rp, 12)}")
for N, tau in [(3,1),(4,1),(5,1),(6,1),(7,1),(8,1)]:
    ac, bc = C.caustic(a, b, N, tau)
    print(f"N={N}")
    for k in range(4):
        s = mpf(k)*mpf('0.917') + mpf('0.05')
        P, _, _ = C.orbit(a, b, ac, bc, s, N); P = [(p[0], p[1]) for p in P]
        Q = [inv(X, f1) for X in P]; pol = antiped(Q, f1)
        # check: every side of the polar polygon is tangent to the circle (O_p, r_p)
        tang = max(abs(abs((sub(Op, pol[i])[0]*(pol[(i+1)%N][1]-pol[i][1]) - sub(Op, pol[i])[1]*(pol[(i+1)%N][0]-pol[i][0])))
                       / sqrt(dot(sub(pol[(i+1)%N], pol[i]), sub(pol[(i+1)%N], pol[i]))) - rp) for i in range(N))
        Adual = area([inv(X, Op) for X in pol]); Aped = area(pedal(Q, f1)); Aalt = area([inv(X, f1) for X in pedal(P, f1)])
        print(f"  start {k}: tangency err {nstr(tang, 3)} | k815 Aped*Adual = {nstr(Aped*Adual, 15)} | k816 Aped/Adual = {nstr(Aped/Adual, 15)} | alt Aalt/Adual = {nstr(Aalt/Adual, 15)}")
