# Count stones-and-bones tilings (trimer covers) of Propp's (a,b)-benzels, from the definitions in
# J. Propp, "Trimer covers in the triangular grid: twenty mostly open problems", arXiv:2206.06472.
# Cells: (i,j,k) in Z^3, i+j+k = 1, -(a-1) <= j-i, k-j, i-k <= b-1; adjacent cells differ by a permutation of (1,-1,0).
# Tiles: stones = 3 mutually adjacent cells (two orientations), bones = 3 collinear cells (three directions).
# T_{i j k}: right stone allowed iff i, left stone iff j, k bone directions allowed.  By the benzel's threefold
# symmetry the count depends only on how many bone directions are allowed; for T112 and T113 both stones are allowed,
# so the left/right convention does not matter.
import sys
from functools import lru_cache
DIRS = [(1, -1, 0), (-1, 1, 0), (0, 1, -1), (0, -1, 1), (-1, 0, 1), (1, 0, -1)]
BONE_DIRS = [(1, -1, 0), (0, 1, -1), (-1, 0, 1)]
add = lambda p, q: (p[0]+q[0], p[1]+q[1], p[2]+q[2])
def cells(a, b):
    out = []
    R = 3*(a + b)
    for i in range(-R, R+1):
        for j in range(-R, R+1):
            k = 1 - i - j
            if all(-(a-1) <= t <= b-1 for t in (j-i, k-j, i-k)): out.append((i, j, k))
    return out
def pos(c):   # planar position of i + j w + k w^2
    import cmath
    w = cmath.exp(2j*cmath.pi/3); z = c[0] + c[1]*w + c[2]*w*w; return (round(z.imag, 9), round(z.real, 9))
def tiles(cellset, nbones, stones=True):
    T = set()
    if stones:
        for c in cellset:
            for u in DIRS:
                for v in DIRS:
                    if u != v and tuple(x-y for x, y in zip(u, v)) in DIRS:
                        t = frozenset([c, add(c, u), add(c, v)])
                        if t <= cellset: T.add(t)
    for e in BONE_DIRS[:nbones]:
        for c in cellset:
            t = frozenset([c, add(c, e), add(add(c, e), e)])
            if t <= cellset: T.add(t)
    return T
def count(a, b, nbones, stones=True):
    cs = sorted(cells(a, b), key=pos); idx = {c: n for n, c in enumerate(cs)}; N = len(cs)
    if N % 3: return 0
    by_first = [[] for _ in range(N)]
    for t in tiles(set(cs), nbones, stones):
        ids = sorted(idx[c] for c in t); m = ids[0]
        by_first[m].append(sum(1 << (x - m) for x in ids))
    sys.setrecursionlimit(100000)
    @lru_cache(maxsize=None)
    def f(p, mask):   # mask: filled cells at positions p, p+1, ... (bit 0 = cell p)
        while p < N and mask & 1: p += 1; mask >>= 1
        if p == N: return 1
        tot = 0
        for tm in by_first[p]:
            if not (tm & mask): tot += f(p, mask | tm)
        return tot
    return f(0, 0)
if __name__ == '__main__':
    # self-test against Propp's Table 11 (T113) values
    t113 = {(3, 3): 3, (3, 4): 1, (4, 4): 10, (4, 5): 18, (5, 6): 84, (5, 7): 142, (6, 6): 459, (7, 7): 5766, (6, 9): 1266, (7, 8): 19057}
    for (a, b), v in t113.items():
        got = count(a, b, 3); print(f"T113({a},{b}) = {got}  (Propp Table 11: {v}) {'OK' if got == v else 'MISMATCH'}", flush=True)
