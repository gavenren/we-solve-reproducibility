# Float screen of many open Reznik-Garcia-Koiller invariants under the We-Solve record definitions.
# Prints the relative spread (max-min)/mean|.| over 6 orbits for each N where the record asserts the invariant.
import sys; sys.path.insert(0, '/home/user/we-solve-reproducibility/elliptic-billiard-k117-k118')
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import check as C
import numpy as np
from mpmath import mpf
def S(W): W = np.array(W); return 0.5*np.sum(W[:,0]*np.roll(W[:,1],-1) - np.roll(W[:,0],-1)*W[:,1])
def inv(X, F): d = X - F; return F + d/(d@d)
def foot(F, U, V): d = V - U; return U + ((F-U)@d)/(d@d)*d
def meet(p1, d1, p2, d2): M = np.array([d1, -d2]).T; t = np.linalg.solve(M, p2 - p1)[0]; return p1 + t*d1
def ped(W, M): n = len(W); return [foot(M, W[i], W[(i+1)%n]) for i in range(n)]
def ant(W, M):
    n = len(W); out = []
    for i in range(n):
        U, V = W[i], W[(i+1)%n]; du, dv = U - M, V - M
        out.append(meet(U, np.array([-du[1], du[0]]), V, np.array([-dv[1], dv[0]])))
    return out
a, b = 1.5, 1.0; c = np.sqrt(a*a-b*b)
f1, f2, O = np.array([c, 0.]), np.array([-c, 0.]), np.zeros(2)   # record convention f1 = (+c, 0)
M1, M2 = np.array([0.3, 0.2]), np.array([-0.5, 0.1])
def outer(P):
    n = len(P); out = []
    for i in range(n):
        U, V = P[i], P[(i+1)%n]
        tu = np.array([-U[1]/b**2, U[0]/a**2]); tv = np.array([-V[1]/b**2, V[0]/a**2])
        out.append(meet(U, tu, V, tv))
    return out
def inner(P, ac, bc):  # contact point of side P_i P_{i+1} with caustic x^2/ac^2 + y^2/bc^2 = 1
    n = len(P); out = []
    for i in range(n):
        U, V = P[i], P[(i+1)%n]; d = V - U; nrm = np.array([-d[1], d[0]]); p = nrm@U
        out.append(np.array([ac**2*nrm[0], bc**2*nrm[1]])/p)
    return out
Q = {}  # name -> (N predicate, function(P, P', P'', ac, bc) -> value)
def reg(name, pred, fn): Q[name] = (pred, fn)
mod4 = lambda r: (lambda N: N % 4 == r)
even = lambda N: N % 2 == 0; odd = lambda N: N % 2 == 1; alln = lambda N: True
reg('k110 A*A\'\'', even, lambda P, P1, P2: S(P)*S(P2))
reg('k111 A\'*A\'\'', even, lambda P, P1, P2: S(P1)*S(P2))
reg('k114 prod|P-f1|', mod4(2), lambda P, P1, P2: np.prod([np.linalg.norm(X-f1) for X in P]))
reg('k115 prod|P\'-f1|', mod4(0), lambda P, P1, P2: np.prod([np.linalg.norm(X-f1) for X in P1]))
for M, mn in ((M1, 'M1'), (M2, 'M2')):
    reg(f'k203a A*A_M {mn}', mod4(0), lambda P, P1, P2, M=M: S(P)*S(ped(P, M)))
    reg(f'k204 A/A_M {mn}', mod4(2), lambda P, P1, P2, M=M: S(P)/S(ped(P, M)))
    reg(f'k303a A\'A\'_M {mn}', mod4(2), lambda P, P1, P2, M=M: S(P1)*S(ped(P1, M)))
    reg(f'k304 A\'/A\'_M {mn}', mod4(0), lambda P, P1, P2, M=M: S(P1)/S(ped(P1, M)))
    reg(f'k401 A\'A*_M {mn}', mod4(2), lambda P, P1, P2, M=M: S(P1)*S(ant(P, M)))
    reg(f'k402 A\'/A*_M {mn}', mod4(0), lambda P, P1, P2, M=M: S(P1)/S(ant(P, M)))
    reg(f'k307 C2(ped_M(P\')) {mn}', even, lambda P, P1, P2, M=M: (lambda W: np.sum([(W[i][0]*W[(i+1)%len(W)][1]-W[i][1]*W[(i+1)%len(W)][0])*(W[i]+W[(i+1)%len(W)]) for i in range(len(W))], 0)/(6*S(W)))(ped(P1, M)))
reg('k203b A*A_O', lambda N: N % 4 != 2, lambda P, P1, P2: S(P)*S(ped(P, O)))
reg('k303b A\'A\'_O', lambda N: N % 4 != 0, lambda P, P1, P2: S(P1)*S(ped(P1, O)))
reg('k403a A_O A*_O', odd, lambda P, P1, P2: S(ped(P, O))*S(ant(P, O)))
for F, fn in ((f1, 'f1'), (f2, 'f2')):
    reg(f'k403b A_f A*_f {fn}', mod4(0), lambda P, P1, P2, F=F: S(ped(P, F))*S(ant(P, F)))
    reg(f'k404 A*_f/A_f {fn}', mod4(2), lambda P, P1, P2, F=F: S(ant(P, F))/S(ped(P, F)))
    reg(f'k405 C0(ant_f(P)) {fn}', even, lambda P, P1, P2, F=F: np.mean(ant(P, F), 0))
    reg(f'k407 C0(ant_f(P\')) {fn}', even, lambda P, P1, P2, F=F: np.mean(ant(P1, F), 0))
    reg(f'k804a A A^dag {fn}', mod4(0), lambda P, P1, P2, F=F: S(P)*S([inv(X, F) for X in P]))
    reg(f'k805 A/A^dag {fn}', mod4(2), lambda P, P1, P2, F=F: S(P)/S([inv(X, F) for X in P]))
    reg(f'k806a A\'^dag/A^dag {fn}', alln, lambda P, P1, P2, F=F: S([inv(X, F) for X in P1])/S([inv(X, F) for X in P]))
reg('k405 C0(ant_O(P))', even, lambda P, P1, P2: np.mean(ant(P, O), 0))
q = lambda P, F: [np.linalg.norm(X - F) for X in ped(P, F)]
qs = lambda P, F: [np.linalg.norm(X - F) for X in ant(P, F)]
reg('k601 (sum q1)(sum q2)', odd, lambda P, P1, P2: sum(q(P, f1))*sum(q(P, f2)))
reg('k602 prod q1 prod q2', alln, lambda P, P1, P2: np.prod(q(P, f1))*np.prod(q(P, f2)))
reg('k603 sum q*1/sum q*2 (=1)', alln, lambda P, P1, P2: sum(qs(P, f1))/sum(qs(P, f2)))
reg('k605a Abar\'1 Abar\'2', odd, lambda P, P1, P2: S(ped(P1, f1))*S(ped(P1, f2)))
reg('k606 Abar1/Abar2', alln, lambda P, P1, P2: S(ped(P, f1))/S(ped(P, f2)))
reg('k606 Abar\'1/Abar\'2', alln, lambda P, P1, P2: S(ped(P1, f1))/S(ped(P1, f2)))
reg('k607 Abar*1/Abar*2 (=1)', mod4(0), lambda P, P1, P2: S(ant(P, f1))/S(ant(P, f2)))
reg('k608 (Abar\'1)*/(Abar\'2)* (=1)', even, lambda P, P1, P2: S(ant(P1, f1))/S(ant(P1, f2)))
reg('k609 Abar\'\'1/Abar\'\'2 (=1)', even, lambda P, P1, P2: S(ped(P2, f1))/S(ped(P2, f2)))
reg('k610 (Abar\'\'1)*/(Abar\'\'2)* (=1)', even, lambda P, P1, P2: S(ant(P2, f1))/S(ant(P2, f2)))
reg('k903a A1dag A2dag', odd, lambda P, P1, P2: S([inv(X, f1) for X in P])*S([inv(X, f2) for X in P]))
reg('k904a A\'1dag A\'2dag', odd, lambda P, P1, P2: S([inv(X, f1) for X in P1])*S([inv(X, f2) for X in P1]))
res = {k: {} for k in Q}
for N in range(3, 11):
    ac, bc = C.caustic(mpf(a), mpf(b), N, 1); ac, bcf = float(ac), float(bc)
    orbs = []
    for k in range(6):
        s = mpf(k)*mpf('0.917') + mpf('0.05')
        Ps, _, _ = C.orbit(mpf(a), mpf(b), mpf(ac), bc, s, N); P = [np.array([float(p[0]), float(p[1])]) for p in Ps]
        orbs.append((P, outer(P), inner(P, ac, bcf)))
    for name, (pred, fn) in Q.items():
        if not pred(N): continue
        vals = np.array([np.atleast_1d(fn(*o)) for o in orbs])
        spread = np.max(np.ptp(vals, 0))/max(1e-300, np.max(np.abs(vals.mean(0))) if vals.mean(0).size else 1)
        res[name][N] = (spread, vals.mean(0))
for name, d in res.items():
    flag = 'FAIL' if any(v[0] > 1e-8 for v in d.values()) else 'ok'
    print(f"{flag:4s} {name:28s} " + "  ".join(f"N={N}:{v[0]:.0e}" for N, v in d.items()))
