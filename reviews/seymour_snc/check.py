"""Checks for the reviews of the OpenAI claim summaries on Seymour's second neighbourhood conjecture.
The proof checked: OpenAI Lemma 2.2 (subset deficit) + Bourneuf–Charbit–Coulomb–Thomassé,
arXiv:2611.32872 (Theorem 1, Lemma 2, Corollary 3).

(a) SNC itself on every labelled oriented graph with n <= 5 vertices and random ones with n = 6..9.
(b) BCCT's structural statements, which hold for EVERY oriented graph G (not only counterexamples):
    for every extension H of G (an oriented supergraph on V(G)) the residual R satisfies
    G ⊆ R+ and R+ is oriented (so R+ is again an extension); Lemma 2: if H is a tournament then
    Phi(R) <= Phi(H); Theorem 1: if H is saturated then Phi(R) <= Phi(H).
    Here X+ = N_G^+[X], b(X) = |X+| - |X|, Phi(H) = sum_v b(H_v), H_v = N_H^+[v],
    R_v = intersection of H_u over u in N_G^-[v].
    Exhaustive over all G and all extensions H for n <= 4; random G with n = 5, 6 for (b) and Lemma 2.
"""
import itertools, random

def snc_ok(n, arcs):
    out = [set() for _ in range(n)]
    for u, v in arcs: out[u].add(v)
    for v in range(n):
        n1 = out[v]; n2 = set()
        for u in n1: n2 |= out[u]
        n2 -= n1 | {v}
        if len(n2) >= len(n1): return True
    return False

def oriented_graphs(n):
    P = list(itertools.combinations(range(n), 2))
    for st in itertools.product(range(3), repeat=len(P)):
        yield [(u, v) if s == 1 else (v, u) for (u, v), s in zip(P, st) if s]

cnt = 0
for n in range(1, 6):
    for arcs in oriented_graphs(n):
        assert snc_ok(n, arcs), (n, arcs); cnt += 1
rnd = random.Random(3); rc = 0
for n in range(6, 10):
    for _ in range(20000 if n < 9 else 5000):
        arcs = []
        for u, v in itertools.combinations(range(n), 2):
            r = rnd.random()
            if r < 0.4: arcs.append((u, v))
            elif r < 0.8: arcs.append((v, u))
        assert snc_ok(n, arcs); rc += 1
print(f"(a) SNC holds on all {cnt} labelled oriented graphs with n <= 5 and on {rc} random ones with n = 6..9")

def closed_out(n, arcs):
    s = [{v} for v in range(n)]
    for u, v in arcs: s[u].add(v)
    return s
def plus(X, Gout): 
    r = set()
    for x in X: r |= Gout[x]
    return r
def b(X, Gout): return len(plus(X, Gout)) - len(X)
def phi(Hs, Gout): return sum(b(Hs[v], Gout) for v in range(len(Hs)))
def residual(n, Gin, Hs):
    return [set.intersection(*[Hs[u] for u in Gin[v]]) for v in range(n)]
def is_extension(n, sets, Gout):
    for v in range(n):
        if not Gout[v] <= sets[v] or v not in sets[v]: return False
    for u in range(n):
        for v in sets[u]:
            if v != u and u in sets[v]: return False
    return True

def extensions(n, arcs):
    have = {frozenset(a) for a in arcs}
    free = [p for p in itertools.combinations(range(n), 2) if frozenset(p) not in have]
    for st in itertools.product(range(3), repeat=len(free)):
        extra = [(u, v) if s == 1 else (v, u) for (u, v), s in zip(free, st) if s]
        yield arcs + extra

def check_graph(n, arcs, full):
    Gout = closed_out(n, arcs)
    Gin = [{v} for v in range(n)]
    for u, v in arcs: Gin[v].add(u)
    exts = list(extensions(n, arcs))
    data = []
    for H in exts:
        Hs = closed_out(n, H); R = residual(n, Gin, Hs)
        Rp = [plus(R[v], Gout) for v in range(n)]
        assert is_extension(n, Rp, Gout)                          # R+ is an extension of G
        assert all(R[v] <= Hs[v] and v in R[v] for v in range(n))
        tour = len(H) == n*(n-1)//2
        if tour: assert phi(R, Gout) <= phi(Hs, Gout)               # Lemma 2
        data.append((frozenset(H), Hs, phi(Hs, Gout), phi(R, Gout)))
    sat = 0
    global VIOL
    VIOL += sum(1 for (A, Hs, pH, pR) in data if pR > pH)
    if full:   # Theorem 1 on saturated extensions
        for (A, Hs, pH, pR) in data:
            if all(pH2 >= pH for (A2, _, pH2, _) in data if A <= A2):
                assert pR <= pH, (n, arcs, sorted(A)); sat += 1
    return len(exts), sat

VIOL = 0
E_tot = S_tot = G_tot = 0
for n in range(2, 5):
    for arcs in oriented_graphs(n):
        e, s = check_graph(n, arcs, True); E_tot += e; S_tot += s; G_tot += 1
print(f"(b) n <= 4: all {G_tot} oriented graphs G, all {E_tot} extensions H: R+ is an extension,"
      f" Lemma 2 holds for every tournament H, Theorem 1 holds for all {S_tot} saturated H")
E2 = S2 = G2 = 0
for n, trials in [(5, 300), (6, 60)]:
    for _ in range(trials):
        arcs = []
        for u, v in itertools.combinations(range(n), 2):
            r = rnd.random()
            if r < 0.35: arcs.append((u, v))
            elif r < 0.7: arcs.append((v, u))
        free = n*(n-1)//2 - len(arcs)
        full = free <= (6 if n == 5 else 5)
        e, s = check_graph(n, arcs, full); E2 += e; S2 += s; G2 += 1
print(f"(b) random G with n = 5, 6: {G2} graphs, {E2} extensions: R+ is an extension, Lemma 2 holds;"
      f" Theorem 1 holds for all {S2} saturated H (checked when at most 6 resp. 5 pairs are free)")
print(f"(c) control: for n <= 4, Phi(R) > Phi(H) occurs for {VIOL} non-saturated extensions,"
      f" so the saturation hypothesis of Theorem 1 cannot be dropped")
assert VIOL > 0
