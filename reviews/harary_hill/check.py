"""Exact checks for the proof of the Harary–Hill conjecture as presented by Balko (arXiv:2610.34444v2),
a streamlined version of OpenAI's proof.

(1) Lemmas 2–4 (pure algebra), in exact rational arithmetic for random distinct nodes:
    Lemma 2 (weighted sums vanish), Lemma 3 (unisolvence on L_s for both spaces),
    Lemma 4 (M(P, Q) = 0 for all Q forces P = 0), for s = 2..5 and random orders.
(2) Lemma 5 / Lemma 6 on actual drawings: random straight-line drawings of K_n (n = 5..8, points in
    general position, random orientation of the edges, random cut in each rotation) are simple and
    polygonal.  We compute J_D exactly and check J_D(z, z') = 0 for random integer cycles, and
    identity (3) for random polynomials H of degree <= n-2 in each variable.
(3) The final inequality chain for odd n on these drawings: the set X = {alpha : a_alpha > 0}
    has |X| = cr(D), as claimed (a_alpha signs antisymmetric under swapping the edges).
"""
import random, itertools
from fractions import Fraction as Fr

rnd = random.Random(2026)

def nodes(n):
    s = set()
    while len(s) < n: s.add(Fr(rnd.randint(-60, 60), rnd.randint(1, 7)))
    return list(s)
def Fprime(ts, i):
    p = Fr(1)
    for j, t in enumerate(ts):
        if j != i: p *= ts[i] - t
    return p
def rank(rows):
    M = [r[:] for r in rows]; rk = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]; M[i] = [a - f*b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk

# ---- (1) algebraic lemmas
for n in range(2, 9):
    ts = nodes(n)
    for a in range(0, n-1):
        assert sum(t**a / Fprime(ts, i) for i, t in enumerate(ts)) == 0
    assert sum(t**(n-1) / Fprime(ts, i) for i, t in enumerate(ts)) == 1   # control: degree n-1 fails
for s in range(2, 6):
    ts = nodes(2*s)
    L = [(i, j) for i in range(s) for j in range(i)] + [(i, j) for i in range(s, 2*s) for j in range(i+1, 2*s)]
    for (a, b) in [(s-1, s-2), (s-2, s-1)]:
        rows = [[ts[i]**p * ts[j]**q for p in range(a+1) for q in range(b+1)] for (i, j) in L]
        assert len(rows) == (a+1)*(b+1) and rank(rows) == len(rows)          # Lemma 3
    for trial in range(3):
        order = list(range(2*s)); rnd.shuffle(order); pos = {v: k for k, v in enumerate(order)}
        Fp = [Fprime(ts, i) for i in range(2*s)]
        def S(i, j): return Fr(0) if i == j else (Fr(1, 2) if pos[i] < pos[j] else Fr(-1, 2))
        # bilinear form B(P, Q) = M(P, Q) on monomial bases P in P_{s-2,s-2}, Q in P_{s-1,s-1}
        Pm = [(p, q) for p in range(s-1) for q in range(s-1)]
        Qm = [(p, q) for p in range(s) for q in range(s)]
        rows = []
        for (p1, q1) in Pm:
            rows.append([sum(S(i, j) * (ts[i]-ts[j]) / (Fp[i]*Fp[j]) * ts[i]**(p1+p2) * ts[j]**(q1+q2)
                             for i in range(2*s) for j in range(2*s)) for (p2, q2) in Qm])
        assert rank(rows) == len(Pm)                                          # Lemma 4: no nonzero P in kernel
print("(1) Lemma 2 (and its failure at degree n-1), Lemma 3 for both spaces (s = 2..5), and Lemma 4"
      " (s = 2..5, random orders) hold in exact arithmetic")

# ---- (2) drawings
def cross(p1, p2, p3, p4):
    def o(a, b, c): return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
    d1, d2, d3, d4 = o(p3, p4, p1), o(p3, p4, p2), o(p1, p2, p3), o(p1, p2, p4)
    return (d1 > 0) != (d2 > 0) and (d3 > 0) != (d4 > 0)
import math
def drawing(n):
    while True:
        P = [(Fr(rnd.randint(0, 400)), Fr(rnd.randint(0, 400))) for _ in range(n)]
        ok = all(((b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])) != 0 for a, b, c in itertools.combinations(P, 3))
        if ok: return P
def J_matrix(n, P, orient):
    E = [(i, j) if orient[(i, j)] else (j, i) for i, j in itertools.combinations(range(n), 2)]
    idx = {e: k for k, e in enumerate(E)}
    m = len(E); J = [[Fr(0)]*m for _ in range(m)]
    # crossings: sign of det(t_e, t_f)
    for a in range(m):
        for b in range(m):
            e, f = E[a], E[b]
            if a == b or set(e) & set(f): continue
            if cross(P[e[0]], P[e[1]], P[f[0]], P[f[1]]):
                te = (P[e[1]][0]-P[e[0]][0], P[e[1]][1]-P[e[0]][1]); tf = (P[f[1]][0]-P[f[0]][0], P[f[1]][1]-P[f[0]][1])
                J[a][b] += 1 if te[0]*tf[1]-te[1]*tf[0] > 0 else -1
    # vertex terms with rotation orders (counterclockwise, random cut)
    cr = 0
    for v in range(n):
        inc = [k for k, e in enumerate(E) if v in e]
        ang = {k: math.atan2(float(P[E[k][1] if E[k][0] == v else E[k][0]][1] - P[v][1]),
                             float(P[E[k][1] if E[k][0] == v else E[k][0]][0] - P[v][0])) for k in inc}
        ccw = sorted(inc, key=lambda k: ang[k]); c = rnd.randrange(len(ccw)); ccw = ccw[c:] + ccw[:c]
        rk = {k: r for r, k in enumerate(ccw)}
        sig = {k: (1 if E[k][0] == v else -1) for k in inc}
        for a in inc:
            for b in inc:
                T = 0 if a == b else (1 if rk[a] < rk[b] else -1)
                J[a][b] += Fr(1, 2) * sig[a] * sig[b] * T
    return E, J
def is_cycle(E, z, n):
    bd = [0]*n
    for k, (u, v) in enumerate(E): bd[v] += z[k]; bd[u] -= z[k]
    return all(x == 0 for x in bd)
def random_cycle(E, n):
    # sum of random directed closed walks expressed in the edge basis
    z = [0]*len(E); idx = {}
    for k, (u, v) in enumerate(E): idx[(u, v)] = (k, 1); idx[(v, u)] = (k, -1)
    for _ in range(3):
        L = rnd.randint(3, n); cyc = rnd.sample(range(n), L); coef = rnd.randint(-3, 3)
        for a, b in zip(cyc, cyc[1:] + cyc[:1]):
            k, sgn = idx[(a, b)]; z[k] += sgn*coef
    return z
tests = 0
for n in range(5, 9):
    for _ in range(4):
        P = drawing(n); orient = {e: rnd.random() < 0.5 for e in itertools.combinations(range(n), 2)}
        E, J = J_matrix(n, P, orient)
        # antisymmetry
        assert all(J[a][b] == -J[b][a] for a in range(len(E)) for b in range(len(E)))
        for _ in range(20):
            z, z2 = random_cycle(E, n), random_cycle(E, n)
            assert is_cycle(E, z, n) and is_cycle(E, z2, n)
            val = sum(z[a]*J[a][b]*z2[b] for a in range(len(E)) for b in range(len(E)))
            assert val == 0, val
            tests += 1
        # control: J does not vanish on non-cycles in general
        assert any(J[a][b] != 0 for a in range(len(E)) for b in range(len(E)))
        # identity (3): random H(u,v,x,y) of degree <= n-2 in each variable (sparse random monomials)
        ts = nodes(n); w = [1/Fprime(ts, i) for i in range(n)]
        sign = {}
        for k, (u, v) in enumerate(E): sign[(u, v)] = (k, 1); sign[(v, u)] = (k, -1)
        for _ in range(3):
            mons = [(rnd.randint(0, n-2), rnd.randint(0, n-2), rnd.randint(0, n-2), rnd.randint(0, n-2), rnd.randint(-5, 5)) for _ in range(4)]
            tot = Fr(0)
            for i in range(n):
                for j in range(n):
                    if i == j: continue
                    a, sa = sign[(i, j)]
                    for k in range(n):
                        for l in range(n):
                            if k == l: continue
                            b, sb = sign[(k, l)]
                            if J[a][b] == 0: continue
                            Hv = sum(c * ts[i]**p * ts[j]**q * ts[k]**r * ts[l]**s_ for p, q, r, s_, c in mons)
                            tot += w[i]*w[j]*w[k]*w[l] * sa*sb*J[a][b] * Hv
            assert tot == 0
        # (3) for odd n: |{alpha in X± : a_alpha > 0}| = cr(D)
        if n % 2 == 1:
            crs = sum(1 for e, f in itertools.combinations(itertools.combinations(range(n), 2), 2)
                      if not set(e) & set(f) and cross(P[e[0]], P[e[1]], P[f[0]], P[f[1]]))
            pos = 0
            for e in itertools.combinations(range(n), 2):
                for f in itertools.combinations(range(n), 2):
                    if set(e) & set(f): continue
                    a, sa = sign[e]; b, sb = sign[f]
                    if J[a][b] == 0: continue
                    i, j = e; k, l = f; u, v, x, y = ts[i], ts[j], ts[k], ts[l]
                    Delta = (u-v)*(x-y)*(u-x)*(u-y)*(v-x)*(v-y)
                    aval = w[i]*w[j]*w[k]*w[l]*sa*sb*J[a][b]*Delta
                    assert aval != 0
                    pos += aval > 0
            assert pos == crs, (pos, crs)
print(f"(2) random straight-line drawings of K_n, n = 5..8 (16 drawings): J_D is antisymmetric,"
      f" J_D(z, z') = 0 for all {tests} pairs of random cycles (Lemma 5), and identity (3) holds for random H (Lemma 6)")
print("(3) for odd n the set {alpha : a_alpha > 0} has exactly cr(D) elements, as used in the proof")
