# Independent ground energies E_n of the periodic spin-2 Heisenberg ring H = sum S_i.S_{i+1}
# in the zero-magnetization sector, with a Collatz-Wielandt enclosure:
# after rotating every other site, the off-diagonal entries of H are <= 0 (for even n),
# so for any positive v, min_s (H'v)_s/v_s <= E_0 <= max_s (H'v)_s/v_s.
import sys, time, numpy as np
from scipy.sparse.linalg import eigsh, LinearOperator
def sector(n):
    h = n // 2
    L = np.arange(5 ** h); digs = np.array([(L // 5 ** k) % 5 for k in range(h)])  # digit k = site k
    ml = (digs - 2).sum(0)
    out = []
    for a in range(5 ** h):                       # code = left + 5^h * right, sites 0..h-1 left
        pass
    # build codes sorted: code = sum s_i 5^i ; enumerate by right part (high digits) then left
    codes = []
    for r in range(5 ** (n - h)):
        mr = sum(((r // 5 ** k) % 5) - 2 for k in range(n - h))
        sel = L[ml == -mr]
        if sel.size: codes.append(sel + r * 5 ** h)
    return np.concatenate(codes).astype(np.int64)
def run(n):
    t = time.time()
    c = sector(n); N = c.size
    s = np.array([(c // 5 ** i) % 5 for i in range(n)], dtype=np.int8)   # n x N
    m = s.astype(np.int64) - 2
    diag = np.zeros(N)
    trans = []
    for i in range(n):
        j = (i + 1) % n
        diag += m[i] * m[j]
        for (a, b, da, db) in ((i, j, 1, -1), (j, i, 1, -1)):          # S+_a S-_b
            ok = (s[a] < 4) & (s[b] > 0)
            rows = np.nonzero(ok)[0]
            new = c[rows] + 5 ** a - 5 ** b
            cols = np.searchsorted(c, new); assert np.all(c[cols] == new)
            ma, mb = m[a][rows], m[b][rows]
            coef = 0.5 * np.sqrt((6 - ma * (ma + 1)) * (6 - mb * (mb - 1)))
            trans.append((rows.astype(np.int32), cols.astype(np.int32), coef))
    # H|x> : (Hx)[col] += coef * x[row] for transition row->col ; symmetric, so also fine as y[rows]+=coef*x[cols]
    def mv(x, sign=1.0):
        x = np.ravel(x); y = diag * x
        for r, cc, cf in trans: y[r] += sign * cf * x[cc]
        return y
    Hop = LinearOperator((N, N), matvec=mv, dtype=np.float64)
    w, v = eigsh(Hop, k=1, which='SA', tol=1e-12)
    E = w[0]; v = np.abs(v[:, 0])
    # smooth with a few steps of power iteration on (cI - H'), H' = rotated (off-diagonals negated)
    cshift = 8.0 * n
    for _ in range(30):
        v = cshift * v - mv(v, -1.0); v /= v.max()
    ratio = mv(v, -1.0) / v
    lo, hi = ratio.min(), ratio.max()
    print(f"n={n:2d} dim={N:9d} lanczos E={E:.8f} E/n={E/n:.8f}  CW enclosure [{lo:.7f}, {hi:.7f}]  ({time.time()-t:.0f}s)", flush=True)
for n in map(int, sys.argv[1:]): run(n)
