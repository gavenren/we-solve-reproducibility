# Family F_j = Cay(Z_{3j+2}, {1,...,j-1, j+1}): check 3-free, arc-maximal 3-free and prime (no nontrivial module)
# for j = 2..40, using the same certified routines as check.py. delta+ = j and j/(3j+2) -> 1/3 > 4/15 once j >= 3.
import importlib.util, sys
spec = importlib.util.spec_from_file_location("chk", "check.py")
src = open("check.py").read().split("n = 15; S = [1, 2, 4, 8]")[0]
ns = {}; exec(src, ns)
for j in range(2, 41):
    n = 3 * j + 2; S = list(range(1, j)) + [j + 1]; adj = ns['arcs_of'](n, S)
    a, b, c = ns['is_3free'](n, adj), ns['arc_maximal'](n, adj), ns['is_prime'](n, adj)
    print(f"j={j} n={n}: 3-free {a}, arc-maximal {b}, prime {c}, delta+ = {j} = {j/n:.4f} n, 4n/15 = {4*n/15:.2f}, exceeds 4n/15: {j > 4*n/15}", flush=True)
