# Width of the right weak order on S_n (n <= 7) via Dilworth: width = |P| - maximum matching in the bipartite
# comparability graph (u < v). Compared with the largest rank size (max Mahonian number). Weak order: u <= v iff
# Inv(u) is a subset of Inv(v), where Inv(w) = {(w(i), w(j)) : i < j, w(i) > w(j)} (value inversions; right weak order).
# Negative control: the same matching routine on a small non-Sperner poset must report width > largest rank.
import itertools, numpy as np, sys
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
def width(n):
    perms = list(itertools.permutations(range(n)))
    inv = []
    for w in perms:
        m = 0
        for i in range(n):
            for j in range(i+1, n):
                if w[i] > w[j]: m |= 1 << (w[j]*n + w[i])
        inv.append(m)
    inv = np.array(inv, dtype=object)
    N = len(perms); rows, cols = [], []
    ranks = [bin(m).count('1') for m in inv]
    byrank = {}
    for k, r in enumerate(ranks): byrank.setdefault(r, []).append(k)
    for u in range(N):
        mu = inv[u]
        for v in range(N):
            if ranks[v] > ranks[u] and (mu & inv[v]) == mu:
                rows.append(u); cols.append(v)
    return dilworth(N, rows, cols), max(len(v) for v in byrank.values()), len(rows)
def dilworth(N, rows, cols):
    A = csr_matrix((np.ones(len(rows), dtype=np.int8), (rows, cols)), shape=(N, N))
    m = maximum_bipartite_matching(A, perm_type='column')
    return N - int((m >= 0).sum())
def control():
    # x0 < x1 (ranks 0, 1); y (rank 0) and z (rank 1) unrelated to anything. Ranks have size 2; {x1, y, z} is an antichain.
    return dilworth(4, [0], [1]), 2
if __name__ == '__main__':
    print("control (non-Sperner toy poset): width, max rank =", control())
    for n in range(1, int(sys.argv[1]) + 1):
        w, r, e = width(n)
        print(f"n={n}: |S_n|={len(list(itertools.permutations(range(n))))}, comparable pairs={e}, width={w}, largest rank={r}, Sperner={w == r}", flush=True)
