"""Checks for Ma–Zhao, 'Turán's conjecture for complete 3-uniform hypergraphs is false'
(arXiv:2612.29241v1), case k = 5, Section 2.

(a) Lemma 2.1: for random class sizes and random colours of the free pairs, the 3-graph
    G = F(R) ∪ X1X2X3 is K_5^(3)-free (brute force over all 5-sets), and R has no induced C5.
(b) The density computation of §2.2 in exact rational arithmetic: with the paper's weights and
    red probabilities, p(U) = 1/2 for every class except S, and the exact expected edge
    density equals 3/4 + 162 eps^3 - 3 w(S) (eta w(Q))^2, which is > 3/4 for small eps.
"""
import random, itertools
from fractions import Fraction as Fr

CL = ['X1','X2','X3','Y1','P','Q','S','U2','V2','U3','V3','Z2','Z3']
Z = {'Z1': {'P','Q','S'}, 'Z2': {'Z2'}, 'Z3': {'Z3'}}
Y = {1: {'Y1'}, 2: {'U2','V2'}, 3: {'U3','V3'}}
W = {i: Y[i] | (Z['Z%d' % i]) for i in (1, 2, 3)}
X = {'X1','X2','X3'}
FREE = {frozenset(p) for p in [('Y1','Q'), ('Q','S'), ('U2','Z2'), ('U3','Z3')]}

def red_rule(a, b):
    """True/False for prescribed pairs, None for free pairs.  a, b are class names (may be equal)."""
    if frozenset((a, b)) in FREE and a != b: return None
    s = {a, b}
    if s <= X: return True
    if a == b and a in ('Y1','Q','S'): return True
    for i in (1, 2, 3):
        xi = 'X%d' % i
        if xi in s and (s - {xi}) and (s - {xi}).pop() in Y[i]: return True
        if (s & X) and (s & X) != {xi} and len(s) == 2:
            other = (s - X)
            if other and other.pop() in Z['Z%d' % i] and xi not in s: return True
    z1 = Z['Z1']
    if len(s) == 2:
        u, v = a, b
        for (A, B) in [(u, v), (v, u)]:
            if A in z1 and B in (W[2] | W[3]): return True
            if A in Y[2] and B == 'Z3': return True
            if A == 'Z2' and B in Y[3]: return True
            if A == 'P' and B in ('Q','S'): return True
            for i in (2, 3):
                if A == 'V%d' % i and B in ('U%d' % i, 'Z%d' % i): return True
    return False

# (a) brute force
def build(sizes, rnd):
    cls = [c for c in CL for _ in range(sizes[c])]
    n = len(cls); R = [[False]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1, n):
            r = red_rule(cls[i], cls[j])
            if r is None: r = rnd.random() < 0.5
            R[i][j] = R[j][i] = r
    return cls, R
def edge(cls, R, i, j, k):
    a, b, c = R[i][j], R[i][k], R[j][k]
    if not (a == b == c): return True
    return sorted((cls[i], cls[j], cls[k])) == ['X1','X2','X3']
rnd = random.Random(7); trials = 0; five = 0
while trials < 400:
    sizes = {c: rnd.choice([0, 0, 1, 1, 2, 3]) for c in CL}
    n = sum(sizes.values())
    if n < 5 or n > 17: continue
    cls, R = build(sizes, rnd)
    E = {t for t in itertools.combinations(range(n), 3) if edge(cls, R, *t)}
    for Sx in itertools.combinations(range(n), 5):
        assert not all(t in E for t in itertools.combinations(Sx, 3)), (sizes, Sx)
        # induced C5 in R: every vertex has red degree 2 inside Sx and red graph connected 5-cycle
        degs = [sum(R[u][v] for v in Sx if v != u) for u in Sx]
        if all(d == 2 for d in degs):
            # 2-regular on 5 vertices: either C5 or C3+... impossible (needs >=3+3); so it's C5
            raise AssertionError(("induced C5", sizes, Sx))
        five += 1
    trials += 1
print(f"(a) Lemma 2.1: {trials} random instances (5..17 vertices, random free pairs),"
      f" {five} five-sets checked: no K_5^(3) in G and no induced C5 in R")

# (b) exact density
def weights(e):
    h = Fr(1, 2)
    w = {'X1': 3*e, 'X2': 3*e, 'X3': 3*e, 'Y1': h - 79*e, 'P': 76*e, 'Q': 152*e, 'S': h - 316*e,
         'U2': 15*e, 'V2': 29*e, 'Z2': 35*e, 'U3': 15*e, 'V3': 29*e, 'Z3': 35*e}
    assert sum(w.values()) == 1 and all(v > 0 for v in w.values())
    return w
def redprob(a, b, e, w):
    r = red_rule(a, b)
    if r is not None: return Fr(int(r))
    s = frozenset((a, b))
    if s == frozenset(('Y1','Q')): return Fr(1, 2)
    if s == frozenset(('Q','S')):
        eta = 389*e / (2*w['S']); return Fr(1, 2) - eta
    return Fr(3, 5)   # U_i Z_i
for e in [Fr(1, 10**4), Fr(1, 10**6), Fr(1, 10**8), Fr(3, 10**9)]:
    w = weights(e)
    r = {(a, b): redprob(a, b, e, w) for a in CL for b in CL}
    p = {U: sum(w[V]*r[(U, V)] for V in CL) for U in CL}
    assert all(p[U] == Fr(1, 2) for U in CL if U != 'S')
    eta = 389*e/(2*w['S'])
    assert p['S'] == Fr(1, 2) - eta*w['Q']
    dens = Fr(0)
    for A in CL:
        for B in CL:
            for C in CL:
                ab, ac, bc = r[(A, B)], r[(A, C)], r[(B, C)]
                pr = 1 - ab*ac*bc - (1-ab)*(1-ac)*(1-bc)
                if sorted((A, B, C)) == ['X1','X2','X3']: pr += 1
                dens += w[A]*w[B]*w[C]*pr
    delta = 162*e**3 - 3*w['S']*(eta*w['Q'])**2
    assert dens == Fr(3, 4) + delta
    print(f"(b) eps = {float(e):.0e}: p(U) = 1/2 for all U != S; exact density - 3/4 = {float(delta):.3e}"
          f" ({'> 0' if delta > 0 else '<= 0'})")

# (c) negative control: if every pair is coloured at random, the same brute force finds K_5^(3)
rnd = random.Random(1); found = False
for _ in range(50):
    sizes = {c: rnd.choice([0, 1, 2]) for c in CL}
    cls = [c for c in CL for _ in range(sizes[c])]; n = len(cls)
    if n < 8: continue
    R = [[False]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1, n): R[i][j] = R[j][i] = rnd.random() < 0.5
    E = {t for t in itertools.combinations(range(n), 3) if edge(cls, R, *t)}
    if any(all(t in E for t in itertools.combinations(Sx, 3)) for Sx in itertools.combinations(range(n), 5)):
        found = True; break
assert found
print("(c) control: with all pairs random, the brute force does find a K_5^(3)")
