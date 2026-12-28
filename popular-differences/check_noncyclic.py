# Exhaustive search in the non-cyclic abelian groups of order < 10 (Z2^2, Z2xZ4, Z2^3, Z3^2) and in Z3 x Z3 x ... none larger.
import itertools
from collections import Counter
def run(mods):
    G = list(itertools.product(*[range(m) for m in mods])); n = len(G)
    add = lambda x, y: tuple((a + b) % m for a, b, m in zip(x, y, mods))
    sub = lambda x, y: tuple((a - b) % m for a, b, m in zip(x, y, mods))
    # all subgroups: closures of subsets of size <= 3 generators
    subs = set()
    for k in range(0, 4):
        for gens in itertools.combinations(G, k):
            H = {tuple([0]*len(mods))}
            while True:
                new = H | {add(h, g) for h in H for g in gens}
                if new == H: break
                H = new
            subs.add(frozenset(H))
    cnt = 0
    for mask in range(1, 1 << n):
        if not mask & 1: continue
        A = [G[i] for i in range(n) if mask >> i & 1]
        r = Counter(sub(x, y) for x in A for y in A)
        if 3 * min(r.values()) <= len(A): continue
        cnt += 1; D = set(r); good = False
        for H in subs:
            cos = set()
            for d in D:
                c = frozenset(add(d, h) for h in H)
                if not c <= D: cos = None; break
                cos.add(c)
            if cos is not None and len(cos) <= 3: good = True; break
        if not good: return cnt, A
    return cnt, None
for mods in [(2, 2), (2, 4), (2, 2, 2), (3, 3)]:
    print("Z/" + " x Z/".join(map(str, mods)), "-> sets with r > |A|/3:", *run(mods))
