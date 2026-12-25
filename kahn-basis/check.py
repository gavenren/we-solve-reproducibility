"""SAT check of Harvey's counterexample to Kahn's basis conjecture (arXiv:2612.37886, Section 3).
Matroid: graphic matroid of the wheel with n spokes s_1..s_n (centre to outer vertex i) and rims
r_i = outer i -- outer i+1 (mod n). B_{i,j} = (odd rims if i=1 else even rims) + (odd spokes if j=1 else even spokes).
We check (a) every B_{i,j} is a spanning tree, and (b) no choice a_{i,j} in B_{i,j} makes every row and every
column a basis (spanning tree), by an exact SAT encoding (one element per cell; within a row/column no
repeated element and no cycle of the wheel fully chosen). Sanity controls: replacing the input by
B_{i,j} = all-even rims + all-even spokes in every cell (a Rota-type instance) must be satisfiable."""
import itertools, networkx as nx
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
def wheel(n):
    E = {('s', i): ('c', i) for i in range(1, n + 1)}
    E.update({('r', i): (i, i % n + 1) for i in range(1, n + 1)})
    return E
def cycles(n, E):
    G = nx.Graph(); lab = {}
    for e, (u, v) in E.items(): G.add_edge(u, v); lab[frozenset((u, v))] = e
    out = []
    for cyc in nx.simple_cycles(G.to_directed()):
        if len(cyc) < 3: continue
        es = frozenset(lab[frozenset((cyc[k], cyc[(k + 1) % len(cyc)]))] for k in range(len(cyc)))
        out.append(es)
    return set(out)
def is_tree(es, E, n):
    G = nx.MultiGraph(); G.add_nodes_from(['c'] + list(range(1, n + 1)))
    for e in es: G.add_edge(*E[e])
    return len(es) == n and nx.is_tree(G)
def instance(n, kind):
    odd = lambda t: [(t, i) for i in range(1, n + 1, 2)]; even = lambda t: [(t, i) for i in range(2, n + 1, 2)]
    if kind == 'harvey':
        return {(i, j): (odd('r') if i == 1 else even('r')) + (odd('s') if j == 1 else even('s'))
                for i in range(1, n + 1) for j in range(1, n + 1)}
    return {(i, j): even('r') + even('s') for i in range(1, n + 1) for j in range(1, n + 1)}
def solvable(n, B, E, C):
    top = [0]; var = {}
    def v(key):
        if key not in var: top[0] += 1; var[key] = top[0]
        return var[key]
    cl = []
    for (i, j), b in B.items():
        lits = [v(('x', i, j, e)) for e in b]
        cl.append(lits)
        for a, c in itertools.combinations(lits, 2): cl.append([-a, -c])
    lines = [[(i, j) for j in range(1, n + 1)] for i in range(1, n + 1)] + \
            [[(i, j) for i in range(1, n + 1)] for j in range(1, n + 1)]
    for L, cells in enumerate(lines):
        for e in E:
            xs = [v(('x', i, j, e)) for (i, j) in cells if e in B[(i, j)]]
            if not xs: continue
            y = v(('y', L, e))
            for a, c in itertools.combinations(xs, 2): cl.append([-a, -c])   # no repeated element in a line
            cl.append([-y] + xs); cl += [[-a, y] for a in xs]             # y <-> element used in line
        for cyc in C:                                                       # no fully chosen cycle
            ys = [var.get(('y', L, e)) for e in cyc]
            if all(ys): cl.append([-y for y in ys])
    with Cadical153(bootstrap_with=cl) as s:
        return s.solve()
for n in (4, 6):                     # n = 8 did not finish within 10 minutes here
    E = wheel(n); C = cycles(n, E)
    B = instance(n, 'harvey')
    assert all(is_tree(b, E, n) for b in B.values())
    print(f'n={n}: wheel has {len(C)} cycles; all {n*n} cells are spanning trees; '
          f'Kahn selection exists: {solvable(n, B, E, C)}; control (Rota-type, all cells equal) satisfiable: '
          f'{solvable(n, instance(n, "control"), E, C)}', flush=True)
