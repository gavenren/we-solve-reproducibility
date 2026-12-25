"""Independent computational check of the construction in the OpenAI proof of the cycle double cover
conjecture, as presented by S. Oum, arXiv:2607.16356v3 (Sections 4-7).

For a cubic 3-edge-connected (multi)graph G it
  1. builds a nowhere-zero F_2^3 flow phi from three spanning trees and Lemma 8 (as in Lemma 10),
  2. sets c_{v,e} = phi(f) for some other edge f at v and d_e = c_{u,e} + c_{v,e} (proof of Prop. 15),
  3. solves t_u + t_v in d_e + <phi(e)> over F_2 (the linear system of Prop. 14) by Gaussian elimination,
  4. forms P_e = t_u + phi(f_u) + <phi(e)> and H_s = {e : s in P_e} (Lemmas 11, 12),
  5. checks that each H_s has all degrees even and every edge lies in exactly two H_s.
Prop. 15 says step 3 never fails; this script counts failures (expected 0). As a control it also
replaces d_e by random vectors, to show the system is not solvable for trivial reasons."""
import random, sys, itertools, networkx as nx

def dot(a, b): return bin(a & b).count('1') & 1          # vectors in F_2^3 as 3-bit ints
def perp_basis(p):                                         # basis of <p>^perp (2 vectors)
    vs = [x for x in range(1, 8) if dot(x, p) == 0]
    return [vs[0], next(x for x in vs if x != vs[0])]

def tree(G, E, rng, heavy=(), forbid=()):
    """Random spanning tree (edge indices) avoiding `heavy` edges where possible and `forbid` edges entirely."""
    H = nx.Graph(); H.add_nodes_from(G)
    for i, (u, v) in enumerate(E):
        if i in forbid: continue
        c = (2 if i in heavy else 0) + rng.random()
        if H.has_edge(u, v) and H[u][v]['w'] <= c: continue
        H.add_edge(u, v, w=c, i=i)
    if not nx.is_connected(H): return None
    return {d['i'] for _, _, d in nx.minimum_spanning_edges(H, weight='w', data=True)}

def flow(G, E, rng):
    """Nowhere-zero F_2^3 flow from three spanning trees and Lemma 8 (as in Lemma 10). The trees are
    found by a randomised search instead of the matroid-union argument of Lemma 7."""
    for _ in range(5000):
        F1 = even_superset(G, E, tree(G, E, rng))
        U1 = set(range(len(E))) - F1
        F2 = even_superset(G, E, tree(G, E, rng, heavy=U1))
        T3 = tree(G, E, rng, forbid=U1 - F2)
        if T3 is None: continue
        Fs = [F1, F2, even_superset(G, E, T3)]
        return [sum(1 << k for k in range(3) if i in Fs[k]) for i in range(len(E))]
    raise RuntimeError('no flow found')

def even_superset(G, E, T):
    """Lemma 8: symmetric difference of fundamental cycles of the non-tree edges."""
    Tg = nx.MultiGraph(); Tg.add_nodes_from(G)
    for i in T: Tg.add_edge(*E[i], i=i)
    F = set()
    for i in set(range(len(E))) - T:
        u, v = E[i]
        path = nx.shortest_path(Tg, u, v)
        cyc = {i}
        for a, b in zip(path, path[1:]):
            cyc.add(next(iter(Tg[a][b].values()))['i'])
        F ^= cyc
    return F

def solve_f2(rows, nvars):
    """rows: list of (mask, rhs) over F_2. Returns a solution as int, or None if inconsistent."""
    piv = {}
    for m, r in rows:
        for c, (pm, pr) in piv.items():
            if m >> c & 1: m ^= pm; r ^= pr
        if m == 0:
            if r: return None
            continue
        c = m.bit_length() - 1
        for c2 in list(piv):
            pm, pr = piv[c2]
            if pm >> c & 1: piv[c2] = (pm ^ m, pr ^ r)
        piv[c] = (m, r)
    x = 0
    for c, (m, r) in piv.items():
        if r: x |= 1 << c
    return x

def cdc(G, rng, control=False):
    E = [(u, v) for u, v, _ in G.edges(keys=True)]
    idx = {v: k for k, v in enumerate(G)}
    inc = {v: [] for v in G}
    for i, (u, v) in enumerate(E): inc[u].append(i); inc[v].append(i)
    phi = flow(G, E, rng)
    assert all(phi), 'flow has a zero'
    assert all(phi[a] ^ phi[b] ^ phi[c] == 0 for a, b, c in inc.values()), 'not a flow'
    c = lambda v, e: phi[next(f for f in inc[v] if f != e)]
    d = [c(u, i) ^ c(v, i) if not control else rng.randrange(8) for i, (u, v) in enumerate(E)]
    rows = []
    for i, (u, v) in enumerate(E):
        for r in perp_basis(phi[i]):                       # r . (t_u + t_v) = r . d_e
            m = 0
            for b in range(3):
                if r >> b & 1: m |= (1 << (3 * idx[u] + b)) ^ (1 << (3 * idx[v] + b))
            rows.append((m, dot(r, d[i])))
    x = solve_f2(rows, 3 * len(idx))
    if x is None: return None
    if control: return True
    t = {v: (x >> (3 * idx[v])) & 7 for v in G}
    P = []
    for i, (u, v) in enumerate(E):
        base = t[u] ^ c(u, i)
        P.append({base, base ^ phi[i]})
        assert P[-1] == {t[v] ^ c(v, i), t[v] ^ c(v, i) ^ phi[i]}, 'P_e not well defined'
    for s in range(8):                                     # Lemma 11
        for v in G:
            assert sum(s in P[i] for i in inc[v]) % 2 == 0, 'H_s not even'
    assert all(len(p) == 2 for p in P)
    return P

def cubic3(n, rng):
    while True:
        G = nx.random_regular_graph(3, n, seed=rng.randrange(1 << 30))
        if nx.edge_connectivity(G) == 3: return nx.MultiGraph(G)

if __name__ == '__main__':
    rng = random.Random(2026)
    import importlib.util, ast
    src = open(__file__.rsplit('/', 2)[0] + '/petersen-coloring/check.py').read()
    mod = ast.parse(src); mod.body = [b for b in mod.body if isinstance(b, (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.Assign))]
    ns = {}; exec(compile(mod, 'petersen-coloring/check.py', 'exec'), ns)   # graph builder only, no SAT run
    snark52 = ns['G']                                      # 52-vertex graph rebuilt in petersen-coloring/
    tests = [('Petersen', nx.MultiGraph(nx.petersen_graph())), ('K4', nx.MultiGraph(nx.complete_graph(4))),
             ('theta (2 vertices, 3 parallel edges)', nx.MultiGraph([(0, 1), (0, 1), (0, 1)])),
             ('52-vertex Petersen-uncolourable snark', nx.MultiGraph(snark52(False)))]
    for name, G in tests:
        G = nx.MultiGraph(G)
        assert all(d == 3 for _, d in G.degree())
        ok = cdc(G, rng) is not None
        print(f'{name}: n={G.number_of_nodes()} cycle double cover built and verified: {ok}')
    tot = fail = cfail = 0
    for n in list(range(4, 41, 2)) * 100 + [60, 80, 100, 200, 500] * 20:
        G = cubic3(n, rng); tot += 1
        fail += cdc(G, rng) is None
        cfail += cdc(G, rng, control=True) is None
    print(f'random cubic 3-edge-connected graphs: {tot}; construction failed: {fail}; '
          f'control with random d_e inconsistent: {cfail}/{tot}')
