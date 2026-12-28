# Seymour-Sullivan rainbow version (Conj 6.8 / 6.1 hypotheses): layers E_1..E_k on V (|V| = n, loopless, overlaps allowed);
# if sum_i delta^+(G_i) >= n there is a rainbow directed cycle (distinct labels on its arcs).
# Monotonicity: deleting arcs or layers only removes rainbow cycles, so it suffices to test layers that are exactly
# out-regular of degree d_i, for degree vectors with sum = n that are not covered by the pair lemma (d_i + d_j >= n).
# Exhaustive for n = 3, 4 over all multisets of layers.
import itertools
def cycles(n):
    res = []
    for L in range(2, n + 1):
        for vs in itertools.permutations(range(n), L):
            if vs[0] == min(vs): res.append([(vs[i], vs[(i + 1) % L]) for i in range(L)])
    return res
def has_rainbow(layers, cyc):
    for C in cyc:
        allowed = [[i for i, E in enumerate(layers) if a in E] for a in C]
        if any(not x for x in allowed): continue
        # bipartite matching arcs -> labels
        match = {}
        def aug(j, seen):
            for i in allowed[j]:
                if i in seen: continue
                seen.add(i)
                if i not in match or aug(match[i], seen): match[i] = j; return True
            return False
        if all(aug(j, set()) for j in range(len(C))): return True
    return False
def regular_layers(n, d):
    outs = [list(itertools.combinations([w for w in range(n) if w != v], d)) for v in range(n)]
    for choice in itertools.product(*outs):
        yield frozenset((v, w) for v in range(n) for w in choice[v])
def vectors(n):
    # degree vectors (sorted, >=1 each) summing to n with no pair summing to >= n
    out = []
    def rec(rest, maxd, cur):
        if rest == 0:
            if len(cur) >= 2 and all(a + b < n for a, b in itertools.combinations(cur, 2)): out.append(tuple(cur))
            return
        for d in range(min(rest, maxd), 0, -1): rec(rest - d, d, cur + [d])
    rec(n, n - 1, []); return out
for n in (3, 4):
    cyc = cycles(n)
    for vec in vectors(n):
        pools = {d: list(regular_layers(n, d)) for d in set(vec)}
        groups = [(d, vec.count(d)) for d in sorted(set(vec))]
        tot = fails = 0
        for combo in itertools.product(*[itertools.combinations_with_replacement(pools[d], c) for d, c in groups]):
            layers = [E for part in combo for E in part]; tot += 1
            if not has_rainbow(layers, cyc): fails += 1
        print(f"n={n} degrees {vec}: {tot} layer multisets, without rainbow cycle: {fails}", flush=True)
# boundary: two layers with d1 + d2 = n - 1 and no rainbow digon <=> E2 = Omega \ F^R with F = E1 diregular
for n in (3, 4, 5):
    Om = {(u, v) for u in range(n) for v in range(n) if u != v}
    cnt_ok = cnt = 0
    for d1 in range(1, n - 1):
        d2 = n - 1 - d1
        for E1 in regular_layers(n, d1):
            for E2 in regular_layers(n, d2):
                nodig = not any((b, a) in E2 for (a, b) in E1)
                if not nodig: continue
                cnt += 1
                indeg = [sum(1 for (a, b) in E1 if b == v) for v in range(n)]
                cnt_ok += (E2 == frozenset(Om - {(b, a) for (a, b) in E1})) and len(set(indeg)) == 1 and indeg[0] == d1
    print(f"n={n}: out-regular pairs (d1+d2=n-1) with no rainbow digon: {cnt}; matching the diregular classification: {cnt_ok}")
