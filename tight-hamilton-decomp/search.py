# Find tight Hamilton decompositions of K_n^(k) for small admissible (n,k) by exact cover (Algorithm X).
import itertools, sys, random, time
from math import comb
def cycles(n, k):
    seen = set()
    for perm in itertools.permutations(range(1, n)):
        if perm[0] > perm[-1]: continue            # fix vertex 0, identify reversal
        order = (0,) + perm
        edges = frozenset(frozenset(order[(i + j) % n] for j in range(k)) for i in range(n))
        if len(edges) == n and edges not in seen:
            seen.add(edges); yield order, edges
def solve(n, k, seed=0):
    random.seed(seed)
    allc = list(cycles(n, k)); random.shuffle(allc)
    X = {frozenset(e): set() for e in itertools.combinations(range(n), k)}
    Y = {}
    for idx, (o, es) in enumerate(allc):
        Y[idx] = list(es)
        for e in es: X[e].add(idx)
    sol = []
    def select(r):
        cols = []
        for j in Y[r]:
            for i in X[j]:
                for kk in Y[i]:
                    if kk != j: X[kk].remove(i)
            cols.append(X.pop(j))
        return cols
    def deselect(r, cols):
        for j in reversed(Y[r]):
            X[j] = cols.pop()
            for i in X[j]:
                for kk in Y[i]:
                    if kk != j: X[kk].add(i)
    def search():
        if not X: return True
        c = min(X, key=lambda c: len(X[c]))
        for r in list(X[c]):
            sol.append(r); cols = select(r)
            if search(): return True
            deselect(r, cols); sol.pop()
        return False
    ok = search()
    return ok, [allc[r][0] for r in sol]
for n, k in [(int(a), int(b)) for a, b in (s.split(',') for s in sys.argv[1:])]:
    assert comb(n, k) % n == 0, (n, k)
    t = time.time(); ok, dec = solve(n, k)
    # independent verification
    if ok:
        used = [frozenset(o[(i + j) % n] for j in range(k)) for o in dec for i in range(n)]
        assert len(used) == comb(n, k) == len(set(used))
    print(f"K_{n}^({k}): {comb(n,k)//n} tight Hamilton cycles needed; found={ok}; verified exact cover; {time.time()-t:.1f}s")
    if ok:
        for o in dec: print("  ", o)
