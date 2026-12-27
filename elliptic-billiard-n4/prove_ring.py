# Faster exact verification with sparse polynomial rings (same identities as prove.py).
# Coefficient field K = Q(a, b); ring K[c, co, s, w] modulo the Groebner basis
#   c^2 - (a^2 - b^2),  s^2 - (1 - co^2),  w^2 - (a^4 s^2 + b^4 co^2)   (leading monomials c^2, s^2, w^2: pairwise coprime).
# Vertex P1 = (a co, b s); P2 = (-a^3 s / w, b^3 co / w)  [equivalent to x1 x2/a^4 + y1 y2/b^4 = 0, P2 on E].
# Elements are kept as fractions num/den of ring elements, reduced modulo the basis after every operation.
import time, sympy as sp
from sympy import QQ
from sympy.polys.rings import ring
A_, B_ = sp.symbols('a b')
K = QQ.frac_field(A_, B_)
R, w, s, c, co = ring('w,s,c,co', K)  # lex w > s > c > co, so leading terms are w^2, s^2, c^2
a = R(K.from_sympy(A_)); b = R(K.from_sympy(B_))
G = [c**2 - (a**2 - b**2), s**2 - (1 - co**2), w**2 - (a**4*(1 - co**2) + b**4*co**2)]
def red(p): return p.rem(G)
class Fr:
    def __init__(s_, n, d=None): s_.n = red(n); s_.d = red(d) if d is not None else R(1)
    def __add__(x, y): y = y if isinstance(y, Fr) else Fr(R(y)); return Fr(x.n*y.d + y.n*x.d, x.d*y.d)
    __radd__ = __add__
    def __neg__(x): return Fr(-x.n, x.d)
    def __sub__(x, y): return x + (-(y if isinstance(y, Fr) else Fr(R(y))))
    def __rsub__(x, y): return (-x) + y
    def __mul__(x, y): y = y if isinstance(y, Fr) else Fr(R(y)); return Fr(x.n*y.n, x.d*y.d)
    __rmul__ = __mul__
    def __truediv__(x, y): y = y if isinstance(y, Fr) else Fr(R(y)); return Fr(x.n*y.d, x.d*y.n)
    def zero(x): return x.n == 0
def V(p, q): return [p if isinstance(p, Fr) else Fr(R(p)), q if isinstance(q, Fr) else Fr(R(q))]
add = lambda P, Q: [P[0]+Q[0], P[1]+Q[1]]; sub = lambda P, Q: [P[0]-Q[0], P[1]-Q[1]]
dot = lambda P, Q: P[0]*Q[0] + P[1]*Q[1]; neg = lambda P: [-P[0], -P[1]]
P1 = V(a*co, b*s); P2 = V(Fr(-a**3*s, w), Fr(b**3*co, w)); P = [P1, P2, neg(P1), neg(P2)]
foci = {1: V(-c, 0), 2: V(c, 0)}
def area(W):
    tot = Fr(R(0))
    for i in range(len(W)): tot = tot + W[i][0]*W[(i+1) % len(W)][1] - W[(i+1) % len(W)][0]*W[i][1]
    return tot * Fr(R(1), R(2))
def inv(X, F):
    d = sub(X, F); n2 = dot(d, d); return [F[0] + d[0]/n2, F[1] + d[1]/n2]
def solve2(m11, m12, m21, m22, r1, r2):
    det = m11*m22 - m12*m21; return [(r1*m22 - m12*r2)/det, (m11*r2 - m21*r1)/det]
def tint(Pa, Pb): return solve2(Pa[0]/(a**2), Pa[1]/(b**2), Pb[0]/(a**2), Pb[1]/(b**2), Fr(R(1)), Fr(R(1)))
def antipedal(W, F):
    out = []
    for i in range(len(W)):
        A1, B1 = W[i], W[(i+1) % len(W)]; dA, dB = sub(A1, F), sub(B1, F)
        out.append(solve2(dA[0], dA[1], dB[0], dB[1], dot(A1, dA), dot(B1, dB)))
    return out
t0 = time.time()
def rep(name, ok): print(f"{name}: {'PROVED' if ok else 'NOT ZERO'} ({time.time()-t0:.0f}s)", flush=True)
rep("P2 on E", (P2[0]*P2[0]/(a**2) + P2[1]*P2[1]/(b**2) - 1).zero())
rep("x1 x2/a^4 + y1 y2/b^4 = 0", (P1[0]*P2[0]/(a**4) + P1[1]*P2[1]/(b**4)).zero())
A = area(P); Pp = [tint(P[i], P[(i+1) % 4]) for i in range(4)]
for j in (1, 2):
    F = foci[j]
    Ad = area([inv(X, F) for X in P]); rep(f"k804,b f{j}: A*A_dagger = 4", (A*Ad - 4).zero())
    Apd = area([inv(X, F) for X in Pp]); rep(f"k806,b f{j}: 2 A'_dagger = A_dagger", (Apd*2 - Ad).zero())
    ant = antipedal(Pp, F); S = area(ant)
    rep(f"k406,b f{j}: C0 = O", (ant[0][0]+ant[1][0]+ant[2][0]+ant[3][0]).zero() and (ant[0][1]+ant[1][1]+ant[2][1]+ant[3][1]).zero())
    C2n = [Fr(R(0)), Fr(R(0))]
    for i in range(4):
        cr = ant[i][0]*ant[(i+1) % 4][1] - ant[i][1]*ant[(i+1) % 4][0]
        C2n = [C2n[0] + cr*(ant[i][0] + ant[(i+1) % 4][0]), C2n[1] + cr*(ant[i][1] + ant[(i+1) % 4][1])]
    rep(f"k406,b f{j}: C2 = f{j}/3", (C2n[0] - S*2*F[0]).zero() and C2n[1].zero())
F = foci[1]; Q = antipedal([inv(X, F) for X in P], F)
M = [[dot(Q[i], Q[i]), Q[i][0], Q[i][1], Fr(R(1))] for i in range(4)]
def det3(m): return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) - m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0]) + m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
def det4(m):
    tot = Fr(R(0))
    for k in range(4):
        minor = [[m[i][jj] for jj in range(4) if jj != k] for i in range(1, 4)]
        term = m[0][k]*det3(minor); tot = tot + (term if k % 2 == 0 else -term)
    return tot
rep("k812,b: polar quadrilateral (antipedal of P_1^dagger w.r.t. f1) is cyclic", det4(M).zero())
