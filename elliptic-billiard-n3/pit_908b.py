# Rigorous proof of k908,b by exact evaluation + degree bounds (polynomial identity on a grid).
#
# Normalize b = 1 (scaling E by k multiplies both pedal areas by k^-2, see README).  Free parameters: a, X.
# Algebraic quantities c, dl, Y, S with  c^2 = a^2-1,  dl^2 = a^4-a^2+1,  Y^2 = 1-X^2,  S^2 = S2(a,X,dl)  (below).
# Let R = Q[a,X][c,dl,Y,S]/(those four relations); R is free over Q[a,X] with basis the 16 squarefree monomials in
# c,dl,Y,S, and reducing modulo the relations is Q[a,X]-linear.  Every quantity is carried as a pair (num, den) of
# elements of R built WITHOUT any division (u/v + w/z = (uz+wv)/(vz), etc.), so the final numerator N of
# (A_1ped - A_2ped) is a fixed element  N = sum_m n_m(a,X) m  of R, and evaluating the same straight-line program at
# integers (a0,X0) yields exactly the coefficients n_m(a0,X0).
# Degree bounds: give weights a:(1,0), X:(0,1), c:(1,0), dl:(2,0), Y:(0,1), S:(5,1).  Each relation replaces v^2 by
# a polynomial of weight <= 2 w(v), so weight bounds add under products and take maxima under sums; hence
# deg_a n_m <= Wa and deg_X n_m <= WX for the weight (Wa, WX) tracked for N.  If n_m(a0,X0) = 0 for all
# a0 in {0..Wa}, X0 in {0..WX}, then n_m = 0 identically, so N = 0 in R, hence the identity holds wherever the
# denominator is nonzero (we check a nonzero value of the denominator at a real configuration).
# Usage: python pit_908b.py weights | python pit_908b.py grid X0   (runs a0 = 0..Wa for that X0)
import sys
CB, DB, YB, SB = 1, 2, 4, 8
class Ctx:
    def __init__(s, a0, X0):
        s.a, s.X = a0, X0
        s.sq = {CB: a0*a0 - 1, DB: a0**4 - a0*a0 + 1, YB: 1 - X0*X0}
ctx = None
class El:
    __slots__ = ('v', 'w')
    def __init__(s, v, w): s.v, s.w = v, w
    @staticmethod
    def scalar(k, w=(0, 0)): v = [0]*16; v[0] = k; return El(v, w)
    @staticmethod
    def mono(bit, w): v = [0]*16; v[bit] = 1; return El(v, w)
    def __add__(s, o): return El([p+q for p, q in zip(s.v, o.v)], (max(s.w[0], o.w[0]), max(s.w[1], o.w[1])))
    def __neg__(s): return El([-p for p in s.v], s.w)
    def __sub__(s, o): return s + (-o)
    def __mul__(s, o):
        out = [0]*16
        for i, p in enumerate(s.v):
            if not p: continue
            for j, q in enumerate(o.v):
                if not q: continue
                mult_into(out, p*q, i, j)
        return El(out, (s.w[0]+o.w[0], s.w[1]+o.w[1]))
def mult_into(out, coef, i, j):
    k = i ^ j; com = i & j
    for bit in (CB, DB, YB):
        if com & bit: coef *= ctx.sq[bit]
    if com & SB:   # S^2 = S2 = s0 + s1*dl
        s0, s1 = ctx.S2
        out[k] += coef*s0
        if k & DB: out[k ^ DB] += coef*s1*ctx.sq[DB]
        else: out[k | DB] += coef*s1
    else:
        out[k] += coef
class F:
    def __init__(s, n, d): s.n, s.d = n, d
    def __add__(s, o): return F(s.n*o.d + o.n*s.d, s.d*o.d)
    def __sub__(s, o): return F(s.n*o.d - o.n*s.d, s.d*o.d)
    def __mul__(s, o): return F(s.n*o.n, s.d*o.d)
    def __truediv__(s, o): return F(s.n*o.d, s.d*o.n)
    def __neg__(s): return F(-s.n, s.d)
def run(a0, X0):
    global ctx
    ctx = Ctx(a0, X0)
    one = El.scalar(1)
    a = El.scalar(a0, (1, 0)); X = El.scalar(X0, (0, 1))
    c = El.mono(CB, (1, 0)); dl = El.mono(DB, (2, 0)); Y = El.mono(YB, (0, 1)); S = El.mono(SB, (5, 1))
    D = (a*a - one)*(a*a - one)
    An = a*a*(dl - one)*(dl - one); Bn = (a*a - dl)*(a*a - dl)
    x = a*X; y = Y
    S2 = D*(An*y*y + Bn*x*x) - An*Bn     # here y*y uses Y^2 = 1 - X^2 (no S involved yet)
    assert all(S2.v[k] == 0 for k in range(16) if k not in (0, DB)) and S2.w[0] <= 10 and S2.w[1] <= 2
    ctx.S2 = (S2.v[0], S2.v[DB])
    f = lambda e: F(e, one)
    A, B = F(An, D), F(Bn, D); s = F(S, D)
    aF, xF, yF, cF, oneF = f(a), f(x), f(y), f(c), f(one)
    def second(x1, y1, m):
        k = y1 - m*x1
        x2 = -(f(El.scalar(2))*m*k) / (oneF/(aF*aF) + m*m) - x1
        return (x2, m*x2 + k)
    mp = (xF*yF + s)/(xF*xF - A); mm = (xF*yF - s)/(xF*xF - A)
    P = [(xF, yF), second(xF, yF, mp), second(xF, yF, mm)]
    def circ(u, v):
        uu = u[0]*u[0] + u[1]*u[1]; vv = v[0]*v[0] + v[1]*v[1]; den = f(El.scalar(2))*(u[0]*v[1] - u[1]*v[0])
        return ((uu*v[1] - vv*u[1]) / den, (vv*u[0] - uu*v[0]) / den)
    def ped2(Fx):   # twice the signed pedal area; pedal vertex H_i - F = (O_i - F)/(2|O_i - F|^2)
        U = [(Pi[0] - Fx, Pi[1]) for Pi in P]; H = []
        for i in range(3):
            o = circ(U[i], U[(i+1) % 3]); r = f(El.scalar(2))*(o[0]*o[0] + o[1]*o[1]); H.append((o[0]/r, o[1]/r))
        t = H[0][0]*H[1][1] - H[1][0]*H[0][1]
        for i in (1, 2): t = t + (H[i][0]*H[(i+1) % 3][1] - H[(i+1) % 3][0]*H[i][1])
        return t
    diff = ped2(-cF) - ped2(cF)
    return diff
if __name__ == '__main__':
    if sys.argv[1] == 'weights':
        d = run(3, 2); print("weights of numerator:", d.n.w, " denominator:", d.d.w); print("numerator zero at (3,2):", all(v == 0 for v in d.n.v))
    elif sys.argv[1] == 'grid':
        X0 = int(sys.argv[2]); Wa = int(sys.argv[3]); bad = []
        for a0 in range(Wa + 1):
            d = run(a0, X0)
            if any(d.n.v): bad.append(a0)
        print(f"X0={X0}: a0=0..{Wa}: nonzero at {bad if bad else 'none'}", flush=True)
    elif sys.argv[1] == 'control':   # negative control: compare f1-pedal with 2x f2-pedal style change: use foci +-c vs +-2c? use a wrong identity
        pass
