"""Erdős #321: R(N) = max |A|, A ⊆ [N], with all subset sums of {1/n : n in A} distinct.
Exact branch and bound (subset-sum sets as big-integer bitsets over lcm(1..N)), then
checks 2^R(N) <= S(N) against the S(N) table (Kominers–Neu / BGMS).
Run: python3 check.py 21 ../erdos-320/table_kominers_neu_e51bf85.txt  (about 10 minutes).
R(1..21) in output.txt agree with OEIS A391592."""
import sys
from math import lcm
NMAX = int(sys.argv[1]); table = [int(x) for x in open(sys.argv[2]).read().split()]
def R(N):
    L = 1
    for n in range(1, N+1): L = lcm(L, n)
    w = [L//n for n in range(N, 0, -1)]   # try large n first (small weights)
    best = [0]
    def dfs(i, bits, size):
        if size > best[0]: best[0] = size
        if size + (N - i) <= best[0]: return
        for k in range(i, N):
            if size + (N - k) <= best[0]: return
            if not (bits & (bits << w[k])):
                dfs(k+1, bits | (bits << w[k]), size+1)
    dfs(0, 1, 0)
    return best[0]
for N in range(1, NMAX+1):
    r = R(N)
    assert 2**r <= table[N]
    print(N, r, "2^R <= S(N) OK", flush=True)
