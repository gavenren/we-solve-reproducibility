# Vertexwise-load rainbow conjecture (record's list interpretation): layers G_1..G_t (loopless, simple) on n vertices,
# sum_i d+_{G_i}(v) >= n for every v  =>  rainbow directed cycle. By monotonicity (deleting arcs only removes rainbow
# cycles) it suffices to test configurations with load exactly n at every vertex. Exhaustive for small (n, t).
# Also checks: Hall's condition on palettes P(v) => rainbow cycle; in every configuration without a rainbow cycle,
# each inclusion-minimal deficient set X has |X| >= 3 and |P(X)| = |X| - 1.
import itertools, sys
def cycles(n):
    res = []
    for L in range(2, n + 1):
        for vs in itertools.permutations(range(n), L):
            if vs[0] == min(vs): res.append([(vs[i], vs[(i + 1) % L]) for i in range(L)])
    return res
def rainbow(cyc, lab):
    for C in cyc:
        allowed = [lab.get(a, ()) for a in C]
        if any(not x for x in allowed): continue
        match = {}
        def aug(j, seen):
            for i in allowed[j]:
                if i in seen: continue
                seen.add(i)
                if i not in match or aug(match[i], seen): match[i] = j; return True
            return False
        if all(aug(j, set()) for j in range(len(C))): return True
    return False
def vertex_choices(n, t, v):
    others = [w for w in range(n) if w != v]
    subsets = [frozenset(s) for k in range(len(others) + 1) for s in itertools.combinations(others, k)]
    return [c for c in itertools.product(subsets, repeat=t) if sum(map(len, c)) == n]
def hall(P, n):
    for k in range(1, n + 1):
        for X in itertools.combinations(range(n), k):
            if len(set().union(*[P[v] for v in X])) < k: return False, X
    return True, None
import sys
cases = [(3, 2), (3, 3), (4, 2)] if len(sys.argv) < 3 else [(int(sys.argv[1]), int(sys.argv[2]))]
for n, t in cases:
    cyc = cycles(n); ch = [vertex_choices(n, t, v) for v in range(n)]
    # symmetry: permuting the layers preserves everything, so vertex 0's choice may be taken minimal in its orbit
    key = lambda c: tuple(tuple(sorted(x)) for x in c)
    ch[0] = [c for c in ch[0] if key(c) == min(key(tuple(c[i] for i in p)) for p in itertools.permutations(range(t)))]
    tot = no_rb = hall_bad = minX_bad = 0
    for conf in itertools.product(*ch):
        tot += 1
        lab = {}
        for v in range(n):
            for i in range(t):
                for w in conf[v][i]: lab.setdefault((v, w), []).append(i)
        rb = rainbow(cyc, lab)
        P = [frozenset(i for i in range(t) if conf[v][i]) for v in range(n)]
        ok, X = hall(P, n)
        if ok and not rb: hall_bad += 1
        if not rb:
            no_rb += 1
            # minimal deficient sets
            defs = [set(X) for k in range(1, n + 1) for X in itertools.combinations(range(n), k)
                    if len(set().union(*[P[v] for v in X])) < k]
            mins = [X for X in defs if not any(Y < X for Y in defs)]
            for X in mins:
                if len(X) < 3 or len(set().union(*[P[v] for v in X])) != len(X) - 1: minX_bad += 1
    print(f"n={n}, t={t}: {tot} load-exactly-n configurations; without rainbow cycle: {no_rb}; "
          f"Hall-but-no-rainbow: {hall_bad}; minimal-deficient-set claim violations: {minX_bad}", flush=True)
