# Croot sumset-progression record: brute-force longest AP (positive difference) in A+A for the no-carry digit sets
# A_{m,q,t} = {1 + sum d_j q^j : 0 <= d_j <= m-1}, expecting exactly 2m-1; plus a non-prime control q.
import itertools
def A(m, q, t): return sorted({1 + sum(d * q ** j for j, d in enumerate(ds)) for ds in itertools.product(range(m), repeat=t)})
def longest_ap(S):
    S = sorted(S); T = set(S); best = 1 if S else 0
    for i, x in enumerate(S):
        for y in S[i + 1:]:
            dlt = y - x
            if x - dlt in T: continue   # only start from the first term
            L = 2
            while x + L * dlt in T: L += 1
            best = max(best, L)
    return best
for m, q, tmax in [(2, 5, 5), (2, 7, 4), (3, 7, 3), (3, 11, 3), (4, 11, 2), (4, 13, 2), (5, 11, 2)]:
    for t in range(1, tmax + 1):
        a = A(m, q, t); s = {x + y for x in a for y in a}
        print(f"m={m} q={q} t={t}: |A|={len(a)}, max A={max(a)} <= q^t={q**t}: {max(a) <= q**t}, longest AP in A+A = {longest_ap(s)} (2m-1 = {2*m-1})")
