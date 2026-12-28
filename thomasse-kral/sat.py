# Thomasse-Kral (Sullivan survey 6.16), simple-digraph repair: a balanced (d+ = d- everywhere) simple digraph on n vertices
# with >= n^2/3 arcs has a directed cycle of length <= 3. Digons are 2-cycles, so a counterexample is an oriented graph.
# SAT (pysat, CaDiCaL): arc variables a(u,v); no digon; no directed triangle; selector s(v,d) => out-deg(v) = in-deg(v) = d
# (sequential-counter "equals" encodings guarded by the selector); total arcs >= m_min. UNSAT = no counterexample.
# Symmetry breaking: vertex 0 has maximum degree. Controls: known triangle-free balanced examples must come out SAT.
import sys, time, math
from pysat.formula import CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Cadical153
def build(n, m_min):
    ids = {}
    def var(key):
        if key not in ids: ids[key] = len(ids) + 1
        return ids[key]
    for u in range(n):
        for v in range(n):
            if u != v: var(('a', u, v))
    for v in range(n):
        for d in range(n): var(('s', v, d))
    a = lambda u, v: ids[('a', u, v)]; s = lambda v, d: ids[('s', v, d)]
    top = len(ids); cl = []
    for u in range(n):
        for v in range(u + 1, n): cl.append([-a(u, v), -a(v, u)])
    for u in range(n):
        for v in range(n):
            for w in range(n):
                if len({u, v, w}) == 3 and u < v and u < w: cl.append([-a(u, v), -a(v, w), -a(w, u)])
    for v in range(n):
        outl = [a(v, w) for w in range(n) if w != v]; inl = [a(w, v) for w in range(n) if w != v]
        cl.append([s(v, d) for d in range(n)])
        for d in range(n):
            for lits in (outl, inl):
                enc = CardEnc.equals(lits=lits, bound=d, top_id=top, encoding=EncType.seqcounter)
                top = max(top, enc.nv)
                for c in enc.clauses: cl.append(c + [-s(v, d)])
    for v in range(1, n):
        for d in range(n):
            for d0 in range(d): cl.append([-s(v, d), -s(0, d0)])
    allarcs = [a(u, v) for u in range(n) for v in range(n) if u != v]
    card = CardEnc.atleast(lits=allarcs, bound=m_min, top_id=top, encoding=EncType.seqcounter)
    cl.extend(card.clauses)
    return cl, a
def solve(n, m_min):
    cl, a = build(n, m_min)
    with Cadical153(bootstrap_with=cl) as S:
        r = S.solve(); M = set(x for x in S.get_model() if x > 0) if r else None
    return r, ([(u, v) for u in range(n) for v in range(n) if u != v and a(u, v) in M] if r else None)
def verify(n, arcs):
    A = set(arcs); outd = [sum(1 for u, v in arcs if u == x) for x in range(n)]; ind = [sum(1 for u, v in arcs if v == x) for x in range(n)]
    tri = any((u, v) in A and (v, w) in A and (w, u) in A for u in range(n) for v in range(n) for w in range(n) if len({u, v, w}) == 3)
    dig = any((v, u) in A for u, v in arcs)
    return outd == ind and not tri and not dig
for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    m_min = math.ceil(n * n / 3); t = time.time()
    r, arcs = solve(n, m_min)
    print(f"n={n}: arcs >= {m_min}: {'SAT (counterexample!) verified=' + str(verify(n, arcs)) + ' ' + str(arcs) if r else 'UNSAT (no counterexample)'}  [{time.time() - t:.1f}s]", flush=True)
    # control: largest achievable arc count found by stepping down
    m = m_min - 1
    while m > 0:
        r2, arcs2 = solve(n, m)
        if r2: print(f"   max arcs of a balanced oriented graph with no directed triangle on {n} vertices: {m}  (n^2/3 = {n*n/3:.2f}); example verified={verify(n, arcs2)}", flush=True); break
        m -= 1
