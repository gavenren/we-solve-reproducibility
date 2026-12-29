# Bey-Henk-Wills volume conjecture (record prb_f97757e1...): vol(P) >= 2^(n-1)(k+1)/n! for full-dimensional
# origin-symmetric lattice polytopes with k interior lattice points (claimed proved by Liu-Tang, arXiv:2612.44341).
# Exhaustive check over P = conv(+-v_1, ..., +-v_m), coordinates in [-R, R], for n = 2 (m <= 3) and n = 3 (m <= 3),
# with exact rational volume (scipy hull facets, then exact determinant sums) and exact interior-point counting.
import itertools, numpy as np
from fractions import Fraction
from math import factorial
from scipy.spatial import ConvexHull
def analyse(pts, n):
    P = np.array(pts, dtype=float)
    try: H = ConvexHull(P)
    except Exception: return None
    if H.volume < 1e-9: return None
    # exact volume: sum over facet simplices with the origin (origin is interior by symmetry)
    vol = Fraction(0)
    for simp in H.simplices:
        M = np.array([pts[i] for i in simp], dtype=object)
        vol += abs(Fraction(int(round(np.linalg.det(np.array(M, dtype=float))))))
    vol /= factorial(n)
    # interior lattice points: strictly inside every facet inequality (integer-normalised)
    R = int(max(abs(c) for p in pts for c in p))
    eq = H.equations
    k = 0
    for z in itertools.product(range(-R, R+1), repeat=n):
        if np.all(eq[:, :n] @ np.array(z) + eq[:, n] < -1e-9): k += 1
    return vol, k, len(H.vertices)
def run(n, R, m):
    vecs = [v for v in itertools.product(range(-R, R+1), repeat=n) if any(v) and v > tuple(-c for c in v)]
    worst = None; eqcases = set(); count = 0
    for S in itertools.combinations(vecs, m):
        pts = [tuple(v) for v in S] + [tuple(-c for c in v) for v in S]
        r = analyse(pts, n)
        if r is None: continue
        vol, k, nv = r; count += 1
        bound = Fraction(2**(n-1)*(k+1), factorial(n))
        ratio = vol / bound
        assert ratio >= 1, (S, vol, k)
        if worst is None or ratio < worst[0]: worst = (ratio, S, vol, k)
        if ratio == 1: eqcases.add((k, nv))
    print(f"n={n} R={R} m={m}: {count} polytopes, min vol/bound = {worst[0]} (e.g. {worst[1]}, vol {worst[2]}, k {worst[3]}); equality cases (k, #vertices): {sorted(eqcases)}")
run(2, 3, 2); run(2, 3, 3); run(2, 2, 4)
run(3, 2, 3); run(3, 1, 4)
