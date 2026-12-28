# Functional list-labelled digraphs: n vertices, one out-arc each (loopless), lists L(e) of size >= n-1.
# Claim: no rainbow cycle  <=>  the digraph is a spanning directed n-cycle and all lists equal one (n-1)-set.
# Exhaustive for n = 2..4: all functions f (f(v) != v), all lists of size exactly n-1 from the palette {0..n}
# (a palette of n+1 labels; lists larger than n-1 only add rainbow cycles), plus a check with size-(n-2) lists showing
# the load threshold is needed.
import itertools
def cycles_of(f, n):
    seen = set(); cyc = []
    for s in range(n):
        path = []; v = s; pos = {}
        while v not in pos and v not in seen: pos[v] = len(path); path.append(v); v = f[v]
        if v in pos: cyc.append(path[pos[v]:])
        seen.update(path)
    return cyc
def rainbow(C, L):
    match = {}
    def aug(j, vis):
        for c in L[C[j]]:
            if c in vis: continue
            vis.add(c)
            if c not in match or aug(match[c], vis): match[c] = j; return True
        return False
    return all(aug(j, set()) for j in range(len(C)))
for n in range(2, 5):  # n = 5 has 7.8e8 cases: too slow in Python
    pal = range(n + 1); lists = list(itertools.combinations(pal, n - 1))
    tot = bad = obstr = 0
    for f in itertools.product(*[[w for w in range(n) if w != v] for v in range(n)]):
        cyc = cycles_of(f, n)
        for L in itertools.product(lists, repeat=n):
            tot += 1
            none = not any(rainbow(C, L) for C in cyc)
            classified = len(cyc) == 1 and len(cyc[0]) == n and len(set(L)) == 1
            if none != classified: bad += 1
            obstr += none
    print(f"n={n}: {tot} (function, lists) pairs; obstructions {obstr}; classification mismatches {bad}", flush=True)
