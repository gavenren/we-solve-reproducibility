"""Small-case checks of Bouchet's 6-flow conjecture (Theorem 1.1 of Han–Li–Lu–Luo, arXiv:2612.40142v1).

Signed multigraphs with loops.  An integer flow puts value a on edge e = uv: contribution a at u and
-sigma(e)*a at v (paper's convention, §1); a negative loop contributes 2a at its vertex, a positive
loop 0.  Flow-admissibility is decided by Bouchet's criterion (connected G is flow-admissible iff it
is not switching-equivalent to a signed graph with exactly one negative edge and no bridge b has a
balanced component in G - b), and cross-checked by finding a nowhere-zero flow with |a| <= 11.

(a) control: the solver finds a signature of the Petersen graph that is flow-admissible but has no
    nowhere-zero 5-flow, so the bound 6 is attained (Bouchet 1983);
(b) random connected signed cubic multigraphs (configuration model, loops and parallel edges kept)
    on 2..12 vertices: every flow-admissible one has a nowhere-zero 6-flow;
"""
import random, itertools, sys
sys.setrecursionlimit(10000)

def balanced(n, edges, sig, keep):
    col = [None]*n
    for s in range(n):
        if col[s] is not None: continue
        col[s] = 1; st = [s]
        while st:
            u = st.pop()
            for i in keep:
                a, b = edges[i]
                if u not in (a, b): continue
                if a == b:
                    if sig[i] < 0: return False
                    continue
                w = b if u == a else a
                want = col[u]*sig[i]
                if col[w] is None: col[w] = want; st.append(w)
                elif col[w] != want: return False
    return True

def components(n, edges, keep):
    par = list(range(n))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for i in keep:
        a, b = edges[i]; par[f(a)] = f(b)
    comp = {}
    for v in range(n): comp.setdefault(f(v), []).append(v)
    return list(comp.values())

def admissible(n, edges, sig):
    m = len(edges); allE = list(range(m))
    if len(components(n, edges, allE)) != 1: raise ValueError
    if not balanced(n, edges, sig, allE):
        for e in allE:
            if balanced(n, edges, sig, [i for i in allE if i != e]): return False
    for e in allE:
        rest = [i for i in allE if i != e]
        comps = components(n, edges, rest)
        if len(comps) == 1: continue           # not a bridge
        for C in comps:
            Cs = set(C); sub = [i for i in rest if edges[i][0] in Cs]
            # balanced check restricted to C
            if balanced(n, edges, sig, sub): return False
    return True

def has_flow(n, edges, sig, K):
    """nowhere-zero integer flow with 1 <= |a| <= K-1, by backtracking with vertex closure."""
    m = len(edges)
    inc = [[] for _ in range(n)]
    for i, (a, b) in enumerate(edges):
        inc[a].append(i)
        if b != a: inc[b].append(i)
    # order edges by BFS so vertices close early
    order = []; seen = set(); vs = [0]; vseen = {0}
    while vs:
        u = vs.pop(0)
        for i in inc[u]:
            if i not in seen: seen.add(i); order.append(i)
            for w in edges[i]:
                if w not in vseen: vseen.add(w); vs.append(w)
    last = {}
    for pos, i in enumerate(order):
        for w in edges[i]: last[w] = pos
    closes = [[] for _ in range(m)]
    for w, pos in last.items(): closes[pos].append(w)
    def contrib(i, a, v):
        x, y = edges[i]
        if x == y: return a - sig[i]*a
        return a if v == x else -sig[i]*a
    tot = [0]*n
    vals = [v for k in range(1, K) for v in (k, -k)]
    def rec(pos):
        if pos == m: return True
        i = order[pos]
        for a in vals:
            for w in set(edges[i]): tot[w] += contrib(i, a, w)
            if all(tot[w] == 0 for w in closes[pos]) and rec(pos+1): return True
            for w in set(edges[i]): tot[w] -= contrib(i, a, w)
        return False
    return rec(0)

# (a) Petersen control
outer = [(i, (i+1) % 5) for i in range(5)]; inner = [(5+i, 5+(i+2) % 5) for i in range(5)]
spokes = [(i, i+5) for i in range(5)]; P = outer + inner + spokes
found = None
for mask in range(1 << 15):
    sig = [(-1 if mask >> j & 1 else 1) for j in range(15)]
    if sum(s < 0 for s in sig) > 6: continue
    if admissible(10, P, sig) and not has_flow(10, P, sig, 5):
        found = sig; break
assert found is not None and has_flow(10, P, found, 6)
neg = [P[j] for j in range(15) if found[j] < 0]
print(f"(a) control: Petersen with negative edges {neg} is flow-admissible, has no nowhere-zero 5-flow,"
      f" and has a nowhere-zero 6-flow")

rnd = random.Random(2026)
def random_cubic(n):
    while True:
        h = [v for v in range(n) for _ in range(3)]; rnd.shuffle(h)
        edges = [(h[2*i], h[2*i+1]) for i in range(len(h)//2)]
        if len(components(n, edges, range(len(edges)))) == 1: return edges
stats = {}
for n in (2, 4, 6, 8, 10, 12):
    tried = adm = 0; target = {2: 300, 4: 1000, 6: 800, 8: 400, 10: 150, 12: 60}[n]
    while adm < target:
        edges = random_cubic(n); sig = [rnd.choice((1, -1)) for _ in edges]
        tried += 1
        a = admissible(n, edges, sig)
        if n <= 4 or a: assert a == has_flow(n, edges, sig, 12), (edges, sig)   # criterion vs explicit flow
        if not a: continue
        adm += 1
        assert has_flow(n, edges, sig, 6), (n, edges, sig)
    stats[n] = (tried, adm)
print("(b) random connected signed cubic multigraphs: every flow-admissible one has a nowhere-zero 6-flow:")
for n, (t, a) in stats.items():
    print(f"    n = {n:2d}: {t} sampled, {a} flow-admissible, all have a 6-flow")
print("    (every graph the criterion calls admissible has an explicit flow with |a| <= 11; for n <= 4 the\n    criterion also agreed on every non-admissible one)")

