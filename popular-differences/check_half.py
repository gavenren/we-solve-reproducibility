# Half threshold: r_A(d) >= |A|/2 for all d in D  =>  D a subgroup or a union of <= 3 cosets of one subgroup?
# Exhaustive over all subsets (containing 0) of the listed abelian groups; reports the first counterexample per group.
import itertools, sys
from collections import Counter
def run(mods, thr):
    G = list(itertools.product(*[range(m) for m in mods])); n = len(G); z = tuple([0]*len(mods))
    add = lambda x, y: tuple((a + b) % m for a, b, m in zip(x, y, mods))
    sub = lambda x, y: tuple((a - b) % m for a, b, m in zip(x, y, mods))
    subs = set()
    for k in range(0, 3):
        for gens in itertools.combinations(G, k):
            H = {z}
            while True:
                new = H | {add(h, g) for h in H for g in gens}
                if new == H: break
                H = new
            subs.add(frozenset(H))
    cnt = 0
    for mask in range(1, 1 << n, 2):
        A = [G[i] for i in range(n) if mask >> i & 1]
        r = Counter(sub(x, y) for x in A for y in A)
        if not thr(min(r.values()), len(A)): continue
        cnt += 1; D = set(r); good = False
        for H in subs:
            cos = set()
            for d in D:
                c = frozenset(add(d, h) for h in H)
                if not c <= D: cos = None; break
                cos.add(c)
            if cos is not None and len(cos) <= 3: good = True; break
        if not good: return cnt, A, len(D), sorted(set(r.values()))
    return cnt, None
half = lambda m, a: 2 * m >= a
groups = [(2,), (3,), (2, 2), (4,), (5,), (6,), (7,), (2, 4), (2, 2, 2), (8,), (3, 3), (9,), (10,), (11,), (13,), (15,), (17,), (19,), (21,)]
for mods in groups:
    print("Z/" + " x Z/".join(map(str, mods)), "half threshold:", *run(mods, half), flush=True)
