"""Check of one ingredient of the OpenAI 'Ten Advances' Chapter 10 compactness
counterexample (openai/ten-proofs, CompactnessAndDegeneracy.lean): the symplectic
generalized quadrangle W(q) incidence graph has no 4- or 6-cycles (girth 8),
(q+1)(q^3+q^2+q+1) edges on 2(q^3+q^2+q+1) vertices, i.e. Theta(n^{4/3}) edges.
This is the classical source of the uniform n^{4/3} lower bound for graphs
containing C4 or C6. Points: projective points of F_q^4; lines: totally isotropic
2-spaces for the form x1y3 - x3y1 + x2y4 - x4y2."""
import itertools, sys
from collections import deque

def run(p):
    F = range(p)
    def norm(v):
        for x in v:
            if x % p:
                inv = pow(x, p-2, p); return tuple(y*inv % p for y in v)
    pts = sorted({norm(v) for v in itertools.product(F, repeat=4) if any(v)})
    idx = {v: i for i, v in enumerate(pts)}
    B = lambda x, y: (x[0]*y[2]-x[2]*y[0]+x[1]*y[3]-x[3]*y[1]) % p
    lines = set()
    for a in pts:
        for b in pts:
            if a < b and B(a, b) == 0:
                span = frozenset(idx[norm(tuple((s*a[i]+t*b[i]) % p for i in range(4)))]
                                 for s in F for t in F if (s, t) != (0, 0))
                lines.add(span)
    lines = list(lines)
    nP, nL = len(pts), len(lines)
    adj = [[] for _ in range(nP+nL)]
    for j, L in enumerate(lines):
        for i in L:
            adj[i].append(nP+j); adj[nP+j].append(i)
    E = sum(len(L) for L in lines)
    girth = 10**9
    for s in range(nP+nL):
        dist = {s: 0}; par = {s: -1}; dq = deque([s])
        while dq:
            u = dq.popleft()
            for w in adj[u]:
                if w not in dist:
                    dist[w] = dist[u]+1; par[w] = u; dq.append(w)
                elif par[u] != w:
                    girth = min(girth, dist[u]+dist[w]+1)
    n = nP+nL
    return nP, nL, E, girth, E / n**(4/3)

ok = True
for p in (2, 3, 5, 7):
    nP, nL, E, g, ratio = run(p)
    exp = p**3+p**2+p+1
    good = (nP == exp == nL and E == (p+1)*exp and g == 8)
    ok &= good
    print("q=%d points=%d lines=%d edges=%d girth=%d edges/n^(4/3)=%.4f %s" % (p, nP, nL, E, g, ratio, "ok" if good else "FAIL"))
print("ALL CHECKS PASSED" if ok else "FAIL")
