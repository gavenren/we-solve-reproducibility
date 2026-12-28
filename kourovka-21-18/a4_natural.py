# A human-readable witness in A4 acting on {1,2,3,4}: search with A2 = {e, (1 2 3)} (generating C3, 2 does not divide 3).
# Composition convention: (p*q)(i) = q(p(i)) (apply p first), matching GAP.
import itertools
pts = range(4)
def parity(p): return sum(p[i] > p[j] for i in range(4) for j in range(i+1, 4)) % 2
A4 = [p for p in itertools.permutations(pts) if parity(p) == 0]
def mul(p, q): return tuple(q[p[i]] for i in pts)
def cyc(p):
    seen, out = set(), []
    for i in pts:
        if i in seen or p[i] == i: continue
        c = [i]; seen.add(i); j = p[i]
        while j != i: c.append(j); seen.add(j); j = p[j]
        out.append('(' + ' '.join(str(x+1) for x in c) + ')')
    return ''.join(out) or '()'
e = (0, 1, 2, 3); t = (1, 2, 0, 3)   # 1->2, 2->3, 3->1
A2 = [e, t]
for A1 in itertools.combinations(A4, 2):
    X = [mul(a, b) for a in A1 for b in A2]
    if len(set(X)) < 4: continue
    for A3 in itertools.combinations(A4, 3):
        P = {mul(x, c) for x in X for c in A3}
        if len(P) == 12:
            print("A1 =", [cyc(p) for p in A1], " A2 =", [cyc(p) for p in A2], " A3 =", [cyc(p) for p in A3]); raise SystemExit
