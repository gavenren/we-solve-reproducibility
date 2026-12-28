# Stanchescu lattice difference sets (record prb_9fbc35fe): (1) brute-force |B_{a,b} - B_{a,b}| against the record's
# formula (q^2-q+1)(2max(a,b)-1) + q(q+1)(a+b-1), q = d-1; (2) balanced a = b vs the Conlon-Lim bound
# (2d-2+1/(d-1))n - (2d^2-4d+3); (3) exact g_2(n) for small n by exhaustive search in a box, vs FHU 3n-3.
import itertools
def B(d, a, b):
    q = d - 1; e = lambda i: tuple(1 if j == i else 0 for j in range(d)); z = tuple([0] * d)
    U = [z] + [e(i) for i in range(d - 2)]
    S = set()
    for u in U:
        for j in range(a): S.add(tuple(u[t] + (j if t == d - 2 else 0) for t in range(d)))
        for j in range(b): S.add(tuple((1 if t == d - 1 else 0) - u[t] + (j if t == d - 2 else 0) for t in range(d)))
    return S
def diff(S): return {tuple(x - y for x, y in zip(s, t)) for s in S for t in S}
bad = 0; rows = 0
for d in range(2, 7):
    q = d - 1
    for a in range(1, 8):
        for b in range(1, 8):
            S = B(d, a, b); assert len(S) == q * (a + b)
            f = (q * q - q + 1) * (2 * max(a, b) - 1) + q * (q + 1) * (a + b - 1)
            rows += 1; bad += len(diff(S)) != f
print(f"formula check d=2..6, a,b=1..7: {rows} cases, mismatches {bad}")
from fractions import Fraction as Fr
ok = True
for d in range(2, 7):
    for a in range(1, 30):
        n = 2 * (d - 1) * a; val = len(diff(B(d, a, a))) if a < 8 else (lambda q: (q*q-q+1)*(2*a-1) + q*(q+1)*(2*a-1))(d - 1)
        lb = (2 * d - 2 + Fr(1, d - 1)) * n - (2 * d * d - 4 * d + 3)
        ok &= (val == lb)
print("balanced a=b equals the large-set lower bound for d=2..6, a<30:", ok)
# exact g_2(n) small n: minimum |A-A| over full-dimensional A in a 4x4 / 5x4 box containing the origin
for n in range(3, 9):
    box = [(x, y) for x in range(5) for y in range(4)]; best = None
    for A in itertools.combinations(box[1:], n - 1):
        A = ((0, 0),) + A
        if all(p[1] == 0 for p in A) or all(p[0] == 0 for p in A): continue
        # full-dimensional: not collinear
        (x0, y0), (x1, y1) = A[0], A[1]
        if all((x1 - x0) * (y - y0) - (y1 - y0) * (x - x0) == 0 for x, y in A): continue
        v = len(diff(A)); best = v if best is None else min(best, v)
    print(f"n={n}: min |A-A| over full-dimensional A in a 5x4 box (origin included) = {best}; FHU bound 3n-3 = {3*n-3}")
