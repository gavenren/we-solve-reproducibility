# Two-label total-load theorem: lists L(e) subset of {1,2} on a loopless simple digraph on n vertices, no rainbow
# directed cycle  =>  sum_v load(v) <= n(n-1). Exhaustive for n <= 4 over all list assignments to all ordered pairs
# With only two labels a rainbow cycle has length <= 2, so 'no rainbow cycle' = 'no rainbow digon' (a pairwise condition);
# we enumerate all assignments satisfying it pair by pair and record the maximum total load.
import itertools, sys
LISTS = [(), (1,), (2,), (1, 2)]
for n in range(2, 5):
    pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
    # per unordered pair, the (L(u,v), L(v,u)) combinations without a rainbow digon
    ok_pair = [(a, b) for a in LISTS for b in LISTS if not (a and b and any(x != y for x in a for y in b))]
    best = 0; cnt = 0
    for combo in itertools.product(ok_pair, repeat=len(pairs)):
        cnt += 1
        best = max(best, sum(len(a) + len(b) for a, b in combo))
    print(f"n={n}: {cnt} assignments with no rainbow digon (= no rainbow cycle, since only digons can be rainbow with 2 labels); "
          f"max total load {best}; n(n-1) = {n*(n-1)}", flush=True)
