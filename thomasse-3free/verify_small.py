# Independent brute-force certificate for the smallest examples found by check.py (different code paths):
# directed cycles of length 2,3 by explicit enumeration; arc-maximality by trying every missing arc; modules by
# checking ALL vertex subsets of size 2..n-1 directly from the definition.
import itertools
def check(n, S):
    E = {(x, (x + s) % n) for x in range(n) for s in S}
    has_short = any((y, x) in E for (x, y) in E) or any((x, y) in E and (y, z) in E and (z, x) in E for x, y, z in itertools.permutations(range(n), 3))
    def short_cycle_through(E2):
        return any((y, x) in E2 for (x, y) in E2) or any((x, y) in E2 and (y, z) in E2 and (z, x) in E2 for x, y, z in itertools.permutations(range(n), 3))
    maximal = all(short_cycle_through(E | {(x, y)}) for x in range(n) for y in range(n) if x != y and (x, y) not in E)
    def is_module(M):
        for v in range(n):
            if v in M: continue
            if len({(v, u) in E for u in M}) > 1 or len({(u, v) in E for u in M}) > 1: return False
        return True
    modules = [M for r in range(2, n) for M in itertools.combinations(range(n), r) if is_module(set(M))]
    outdeg = min(sum(1 for (a, b) in E if a == x) for x in range(n)); indeg = min(sum(1 for (a, b) in E if b == x) for x in range(n))
    print(f"Cay(Z{n},{S}): short cycle {has_short}, arc-maximal {maximal}, nontrivial modules {len(modules)}, delta+ {outdeg}, delta- {indeg}, 4n/15 = {4*n/15:.3f}, n = 3k+1: {(n-1)%3==0}")
check(11, [1, 2, 4]); check(14, [1, 2, 3, 5]); check(15, [1, 2, 4, 8])
print("negative control (should report modules > 0):"); check(6, [1, 3, 5]); check(8, [2, 6, 1, 3, 5, 7][:4])
