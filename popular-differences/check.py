# Lev's question: r_A(d) > |A|/3 for all d in D = A - A  =>  D a subgroup or a union of <= 3 cosets of a common subgroup?
# (1) exact check of the record's example in Z/3 x Z/7; (2) exhaustive search over all subsets of Z/n, n <= NMAX.
import itertools, sys
from collections import Counter
def subgroups_cyclic(n): return [frozenset(range(0, n, n // h)) for h in range(1, n + 1) if n % h == 0]
def is_union_of_cosets(D, H, add):
    D = set(D); cos = set()
    for d in D:
        c = frozenset(add(d, h) for h in H)
        if not c <= D: return None
        cos.add(c)
    return len(cos)
def ok_structure(D, subgroups, add):
    # True if D is a subgroup or a union of <= 3 cosets of one subgroup
    for H in subgroups:
        k = is_union_of_cosets(D, H, add)
        if k is not None and k <= 3: return True
    return False
# (1) Z/3 x Z/7
add = lambda x, y: ((x[0] + y[0]) % 3, (x[1] + y[1]) % 7)
sub = lambda x, y: ((x[0] - y[0]) % 3, (x[1] - y[1]) % 7)
A = [(a, 0) for a in range(3)] + [(0, 1), (1, 1)] + [(a, 2) for a in range(3)]
r = Counter(sub(x, y) for x in A for y in A)
G = [(a, b) for a in range(3) for b in range(7)]
subs = [frozenset([(0, 0)]), frozenset((a, 0) for a in range(3)), frozenset((0, b) for b in range(7)), frozenset(G)]
print("example: |A| =", len(A), "|D| =", len(r), "min r =", min(r.values()), "> |A|/3:", 3 * min(r.values()) > len(A),
      "| D a subgroup or <=3 cosets:", ok_structure(set(r), subs, add))
print("  multiplicities by height:", {h: sorted(v for (a, b), v in r.items() if b == h % 7) for h in (-2, -1, 0, 1, 2)})
# (2) exhaustive in Z/n
NMAX = int(sys.argv[1])
for n in range(2, NMAX + 1):
    subsn = subgroups_cyclic(n); addn = lambda x, y: (x + y) % n; found = None; cnt = 0
    for mask in range(1, 1 << n):
        if not mask & 1: continue  # translate so 0 in A
        A = [i for i in range(n) if mask >> i & 1]
        r = Counter((x - y) % n for x in A for y in A)
        if 3 * min(r.values()) > len(A):
            cnt += 1
            if not ok_structure(set(r), subsn, addn): found = A; break
    print(f"Z/{n}: {cnt} sets (containing 0) with r > |A|/3 checked before stop; counterexample: {found}")
