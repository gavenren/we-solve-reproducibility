"""Independent checks for ECON-C78-511-A1/A2 (proposal-total spectrum of doubly prime instances).

Definitions implemented directly from the catalogue statement:
 - Reach(I): all (h,q) states reachable by legal serial DA steps (BFS);
 - F = {F(q)}, behavioural primality: no partition E = E1 u E2 with F = product of projections.
   A factor cannot split a proposer's prefix events (projection with the empty set is reachable),
   so it suffices to test proposer bipartitions; for those the product test is exact.
 - input primality: no nontrivial input-independent partition (tested over all proposer subsets
   S with |S|<n and the forced receiver set).
Checks:
 1. n=3, all 6^6 instances: the set of Q* over doubly prime instances is {5,6,7};
    behavioural primality <=> terminal proposal graph connected, on every instance.
 2. random instances n=4,5: the same equivalence.
 3. the attempt's cyclic construction for n=2..8 and every Q in [2n-1, n^2-n+1]:
    no repeated pair, DA total = Q, behaviourally prime (direct test), input prime.
"""
import itertools, random

def reach(prefP, prefR, n):
    rank = [{p: k for k, p in enumerate(prefR[r])} for r in range(n)]
    start = (tuple([-1]*n), tuple([0]*n))
    seen = {start}; stack = [start]
    while stack:
        h, q = stack.pop()
        held = set(x for x in h if x >= 0)
        for p in range(n):
            if p in held or q[p] >= n: continue
            r = prefP[p][q[p]]
            h2 = list(h); q2 = list(q); q2[p] += 1
            if h[r] < 0 or rank[r][p] < rank[r][h[r]]: h2[r] = p
            st = (tuple(h2), tuple(q2))
            if st not in seen: seen.add(st); stack.append(st)
    return seen

def analyse(prefP, prefR, n):
    states = reach(prefP, prefR, n)
    fam = set(q for h, q in states)
    terminal = [q for h, q in states if all(x >= 0 for x in h)]
    qs = set(terminal); assert len(qs) == 1, "schedule dependence?"
    qstar = terminal[0]
    # behavioural primality via proposer bipartitions
    prime = True
    for k in range(1, n):
        for S in itertools.combinations(range(n), k):
            if 0 not in S: continue  # complementary pairs identified
            Sset = set(S)
            proj1 = set(tuple(q[p] if p in Sset else 0 for p in range(n)) for q in fam)
            proj2 = set(tuple(q[p] if p not in Sset else 0 for p in range(n)) for q in fam)
            prod = set(tuple(a[p] + b[p] for p in range(n)) for a in proj1 for b in proj2)
            if prod == fam: prime = False; break
        if not prime: break
    # terminal proposal graph connectivity
    edges = [(p, prefP[p][j]) for p in range(n) for j in range(qstar[p])]
    parent = list(range(2*n))
    def f(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for p, r in edges: parent[f(p)] = f(n + r)
    connected = len(set(f(x) for x in range(2*n))) == 1
    # input primality: no partition of everything into >=2 disjoint input blocks
    blocks = []
    for k in range(1, n):
        for S in itertools.combinations(range(n), k):
            B = frozenset(prefP[S[0]][:k])
            if all(frozenset(prefP[p][:k]) == B for p in S) and all(frozenset(prefR[r][:k]) == frozenset(S) for r in B):
                blocks.append(frozenset(S))
    def cover(rest):
        if not rest: return True
        x = min(rest)
        return any(x in b and b <= rest and cover(rest - b) for b in blocks)
    iprime = not cover(frozenset(range(n)))
    return sum(qstar), prime, connected, iprime

perms3 = list(itertools.permutations(range(3)))
spectrum = set(); eqfail = 0; tot = 0
for PP in itertools.product(perms3, repeat=3):
    for RR in itertools.product(perms3, repeat=3):
        Q, prime, conn, ip = analyse(PP, RR, 3); tot += 1
        if prime != conn: eqfail += 1
        if prime and ip: spectrum.add(Q)
print(f"1. n=3: {tot} instances; Q* over doubly prime = {sorted(spectrum)} (claimed 5..7); "
      f"behavioural-prime != connected on {eqfail} instances")

rng = random.Random(511)
for n, trials in [(4, 3000), (5, 800)]:
    bad = 0; seenQ = set()
    for _ in range(trials):
        PP = [rng.sample(range(n), n) for _ in range(n)]; RR = [rng.sample(range(n), n) for _ in range(n)]
        Q, prime, conn, ip = analyse(PP, RR, n)
        if prime != conn: bad += 1; print('   equivalence failure', PP, RR)
        if prime and not ip: bad += 1; print('   implication failure', PP, RR)
        if prime: seenQ.add(Q)
        assert 2*n-1 <= Q <= n*n-n+1 or not prime
    print(f"2. n={n}: {trials} random instances, equivalence/implication failures: {bad}; totals seen among prime: {sorted(seenQ)}")

def construct(n, ell):
    lists = {p: [] for p in range(n)}; arrivals = {r: [] for r in range(n)}
    for i in range(n-1):
        lists[i].append(i); arrivals[i].append(i)
    free = n-1
    for k in range(ell):
        r = k % (n-1)
        assert r not in lists[free], "repeated pair"
        lists[free].append(r); old = arrivals[r][-1]; arrivals[r].append(free); free = old
    assert n-1 not in lists[free]
    lists[free].append(n-1); arrivals[n-1].append(free)
    prefP = [lists[p] + [r for r in range(n) if r not in lists[p]] for p in range(n)]
    prefR = [list(reversed(arrivals[r])) + [p for p in range(n) if p not in arrivals[r]] for r in range(n)]
    return prefP, prefR
for n in range(2, 9):
    ok = 0; total = 0
    for Qt in range(2*n-1, n*n-n+2):
        prefP, prefR = construct(n, Qt-n); total += 1
        Q, prime, conn, ip = analyse(prefP, prefR, n)
        ok += (Q == Qt and prime and conn and ip)
    print(f"3. n={n}: {ok}/{total} constructed instances have Q*=target, behaviourally prime, connected, input prime")
