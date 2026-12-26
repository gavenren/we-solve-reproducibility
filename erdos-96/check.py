"""High-precision instance of the finite construction (Theorem 1.3 / Lemma 2.1 /
Section 3) in Kruer-Kohlmeyer-Price, 'Unit distances in convex polygons'
(github.com/lkruer/erdos-96-97-proof), for d = 2 and q = 2.

Labels: middle levels graph of [2d-1]; points a_A(eps), a_B(eps) from (10);
rotations w_e chosen (closest to 1) so that |a_A - a_B w_e| = 1 exactly;
P = { b_i W_a }. We check: |P| = v q^m, all points distinct, the support
inequality <x, y-x> < 0 for all x != y (strict convex position), and count
unit-distance pairs (|dist - 1| < 1e-40 at 60-digit precision); the paper's
Lemma 2.1 promises >= m (q-1) q^(m-1). The products W_a are distinct here
without the paper's radius perturbation (checked directly).
"""
import itertools, sys
import mpmath as mp
mp.mp.dps = 60

def construct(d, q, eps):
    U = range(1, 2*d)
    L = [frozenset(c) for c in itertools.combinations(U, d-1)]
    R = [frozenset(c) for c in itertools.combinations(U, d)]
    z = {j: mp.mpf(5)**(j-1) for j in U}
    X = lambda A: sum((z[j] for j in A), mp.mpf(0))
    T = lambda A: 1 + sum((z[j]**2 for j in A), mp.mpf(0))
    C = lambda x, t: x**2 + t/2
    D = lambda x, t: -x**2 + t/2
    b = {}
    for A in L: b[A] = mp.mpc(eps*X(A), -mp.mpf(1)/2 + eps**2*C(X(A), T(A)))
    for B in R: b[B] = mp.mpc(-eps*X(B), mp.mpf(1)/2 + eps**2*D(X(B), T(B)))
    E = [(A, B) for A in L for B in R if A < B]
    w = []
    for A, B in E:
        zz = b[A]*mp.conj(b[B]); K = (abs(b[A])**2 + abs(b[B])**2 - 1)/2
        phi = mp.arg(zz); ac = mp.acos(K/abs(zz))
        th = min((phi - ac, phi + ac), key=lambda t: abs(mp.sin(t/2)))
        w.append(mp.expjpi(th/mp.pi))
    pts = []
    for a in itertools.product(range(q), repeat=len(E)):
        W = mp.mpc(1)
        for e, k in enumerate(a):
            if k: W *= w[e]**k
        for i in L + R: pts.append(b[i]*W)
    return L, R, E, pts

def run(d, q, eps):
    L, R, E, pts = construct(d, q, eps)
    v, m = len(L) + len(R), len(E)
    N = len(pts)
    mind = min(abs(pts[i]-pts[j]) for i in range(N) for j in range(i+1, N))
    worstH = max(mp.re(pts[i]*mp.conj(pts[j]-pts[i])) for i in range(N) for j in range(N) if i != j)
    unit = sum(1 for i in range(N) for j in range(i+1, N) if abs(abs(pts[i]-pts[j]) - 1) < mp.mpf(10)**-40)
    deg = [sum(1 for j in range(N) if j != i and abs(abs(pts[i]-pts[j]) - 1) < mp.mpf(10)**-40) for i in range(N)]
    promised = m*(q-1)*q**(m-1)
    print("d=%d q=%d eps=%s: |P|=%d (v q^m=%d) min pair distance=%s max <x,y-x>=%s unit pairs=%d (Lemma 2.1 >= %d) min degree=%d"
          % (d, q, eps, N, v*q**m, mp.nstr(mind, 5), mp.nstr(worstH, 5), unit, promised, min(deg)))
    return N == v*q**m and mind > 0 and worstH < 0 and unit >= promised

ok = run(2, 2, mp.mpf('0.0001'))
# (q = 3 needs ~60-digit arithmetic on 19M pairs because the support margins are ~1e-21; not run.)
print("ALL CHECKS PASSED" if ok else "FAIL")
