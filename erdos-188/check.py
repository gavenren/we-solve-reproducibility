"""Independent check of the finite part of the proof of E^2 -> (l_2, l_7) (Hoff, Hu, Liu, arXiv:2611.14131v1, Thm 1):
 (1) the 18-point strip P, its 33 unit pairs and its six l_7 copies;
 (2) Lemma 20: with the integer coefficients of Appendix B.3 (Tables 14-16, typed in by hand below), the quadratic
     L = -1 + sum c_p r_p + sum a_pq r_p r_q is >= 0 on every red set with no unit pair that meets all six l_7's;
     also the count 751 of such sets;
 (3) the coefficient sums by squared distance (Table 4) and sum c_p = -319, hence the kernel K_7 of (3.2);
 (4) K_7(t) < 0 for all t >= 0: rigorous stepping on [0, 100] with the derivative bound
     |K_7'| <= sum |A_q| sqrt(q) (|J_0'| = |J_1| <= 1, a cruder bound than the paper's), evaluated with mpmath,
     and the tail t >= 100 via |J_0(x)| <= sqrt(2/(pi x)).
"""
import itertools, math
import mpmath as mp
c0 = [0, -54, -54, -16, -2, 15, -46, -1, 26]
c1 = [18, -16, -52, 1, -18, -23, -44, -53, 0]
A00 = """- -100 0 0 0 0 0 0 0
- - -100 -2 -11 -12 14 -16 11
- - - -100 -54 -100 -58 -22 -43
- - - - -100 -95 -100 -60 -55
- - - - - -100 -87 -92 -58
- - - - - - -100 -63 -58
- - - - - - - -100 -42
- - - - - - - - 100
- - - - - - - - -"""
A11 = """- 100 -38 -52 -52 -49 -43 5 0
- - 100 -57 -77 -46 -13 -12 0
- - - 100 -77 -100 -57 20 0
- - - - 100 -95 -100 -12 0
- - - - - 100 -60 -10 0
- - - - - - 100 1 0
- - - - - - - 100 0
- - - - - - - - 100
- - - - - - - - -"""
A01 = """-100 0 0 0 0 0 0 0 0
-100 -100 40 14 31 30 57 26 0
77 -100 -100 99 78 79 100 59 0
63 85 -100 -100 93 67 68 26 0
63 57 100 -100 -100 84 56 28 0
52 61 65 70 -100 -100 85 7 0
67 96 100 73 100 -89 100 39 0
-85 93 90 58 60 88 100 100 0
-90 -80 63 47 60 60 75 100 100"""
def parse(s): return [[None if x == '-' else int(x) for x in row.split()] for row in s.strip().split('\n')]
A00, A11, A01 = parse(A00), parse(A11), parse(A01)
pts = [(i, j) for i in range(2) for j in range(9)]
c = {(0, j): c0[j] for j in range(9)} | {(1, j): c1[j] for j in range(9)}
a = {}
for j in range(9):
    for k in range(9):
        if A00[j][k] is not None: a[frozenset([(0, j), (0, k)])] = A00[j][k]
        if A11[j][k] is not None: a[frozenset([(1, j), (1, k)])] = A11[j][k]
        a[frozenset([(0, j), (1, k)])] = A01[j][k]
assert len(a) == 153
def Q(p, q):
    di, dj = q[0]-p[0], q[1]-p[1]; return di*di + di*dj + dj*dj      # |v_p - v_q|^2 in the triangular lattice
unit = [frozenset(e) for e in itertools.combinations(pts, 2) if Q(*e) == 1]
assert len(unit) == 33
lines = [[(i, j) for j in range(s, s+7)] for i in range(2) for s in range(3)]
# all unit-step 7-term progressions inside P are exactly these six
idx = set(pts); found = []
for p in pts:
    for d in [(1, 0), (0, 1), (1, -1), (-1, 0), (0, -1), (-1, 1)]:
        L7 = [(p[0]+k*d[0], p[1]+k*d[1]) for k in range(7)]
        if all(x in idx for x in L7): found.append(frozenset(L7))
assert set(found) == {frozenset(l) for l in lines}
cnt = 0; minL = None
for mask in range(1 << 18):
    R = {pts[k] for k in range(18) if mask >> k & 1}
    if any(e <= R for e in unit): continue
    if not all(any(x in R for x in l) for l in lines): continue
    cnt += 1
    L = -1 + sum(c[p] for p in R) + sum(a[frozenset(e)] for e in itertools.combinations(sorted(R), 2))
    minL = L if minL is None else min(minL, L)
    assert L >= 0, (sorted(R), L)
assert cnt == 751
# control: the all-blue colouring (which contains blue l_7) gives L = -1 < 0, so the l_7 condition is needed
assert -1 + 0 < 0
print(f"(1)-(2) 33 unit pairs, six l_7 copies; 751 admissible red sets; min L = {minL} >= 0 (Lemma 20)")
sums = {}; mult = {}
for e, v in a.items():
    p, q = sorted(e); d = Q(p, q); sums[d] = sums.get(d, 0) + v; mult[d] = mult.get(d, 0) + 1
table4 = {1: (33, -489), 3: (15, 1035), 4: (14, -669), 7: (13, 600), 9: (12, -700), 13: (11, 548), 16: (10, -355),
          21: (9, 441), 25: (8, -105), 31: (7, 339), 36: (6, -114), 43: (5, -139), 49: (4, 16), 57: (3, -90)}
for d in sorted(mult):
    if d in table4: assert (mult[d], sums[d]) == table4[d], (d, mult[d], sums[d])
    else: assert sums[d] == 0, (d, sums[d])
assert sum(c.values()) == -319
print("(3) Table 4 reproduced from Tables 14-16 (classes 64, 73 sum to 0); sum c_p = -319")
Aq = {d: v for d, (m, v) in table4.items()}
def K7(t): return -319 + sum(v*mp.besselj(0, mp.sqrt(d)*t) for d, v in Aq.items())
D = sum(abs(v)*math.sqrt(d) for d, v in Aq.items())
mp.mp.dps = 30
t = mp.mpf(0); steps = 0; worst = -1e9
while t < 100:
    k = K7(t); assert k < 0; worst = max(worst, float(k))
    t += -k/(2*D); steps += 1
tail = sum(abs(v)*math.sqrt(2/math.pi)/(d**0.25) for d, v in Aq.items())
assert -319 + tail/math.sqrt(100) < 0
print(f"(4) K_7 < 0 on [0,100] ({steps} certified steps, |K_7'| <= {D:.1f}, max sampled value {worst:.3f}); "
      f"for t >= 100, K_7 <= -319 + {tail:.1f}/sqrt(t) < 0")
