"""Check Chojecki's d(k,3)=6 counterexample (arXiv:2607.15296, Sec. 4) by SAT.

A permutation pi of A^3 lies in (sigma G)^d iff it has a d-step route (Lemma 15):
middle words z(x) of length d-3 such that, with S(x) = x z(x) pi(x), every
sliding window S(x)[t:t+3], t=1..d-1, is a bijection A^3 -> A^3.
We encode this as SAT and test:
  * the paper's permutation pi_k built from M_k (k=3,4): 5 steps UNSAT, 6 steps SAT;
  * k=2: every permutation of A^3 (8! of them) routes in 5 steps (d(2,3)=5);
  * random permutations for k=3 route in 6 steps (Prop. 16).
"""
import itertools, random, sys
from pysat.solvers import Cadical153

def routable(pi, k, d):
    W = list(itertools.product(range(k), repeat=3))
    m = d - 3
    nv = [0]
    def new():
        nv[0] += 1; return nv[0]
    var = {(x, p, a): new() for x in W for p in range(m) for a in range(k)}
    cl = []
    for x in W:
        for p in range(m):
            lits = [var[(x, p, a)] for a in range(k)]
            cl.append(lits)
            cl += [[-u, -v] for u, v in itertools.combinations(lits, 2)]
    def letter(x, i):  # position i in S(x), 0-based; length 3+m+3
        if i < 3: return ('c', x[i])
        if i < 3 + m: return ('v', i - 3)
        return ('c', pi[x][i - 3 - m])
    for t in range(1, d):
        for x, y in itertools.combinations(W, 2):
            clause = []; differ = False
            for i in range(t, t + 3):
                a, b = letter(x, i), letter(y, i)
                if a[0] == 'c' and b[0] == 'c':
                    if a[1] != b[1]: differ = True; break
                    continue
                e = new()
                if a[0] == 'c':
                    cl.append([e, -var[(y, b[1], a[1])]])
                elif b[0] == 'c':
                    cl.append([e, -var[(x, a[1], b[1])]])
                else:
                    for c in range(k):
                        cl.append([e, -var[(x, a[1], c)], -var[(y, b[1], c)]])
                clause.append(-e)
            if differ: continue
            cl.append(clause)   # empty clause = impossible
    if any(len(c) == 0 for c in cl): return False
    with Cadical153(bootstrap_with=cl) as s:
        return s.solve()

def paper_perm(k):
    # M_k: edges L_{b,c} -> R_{d,e}, as (L, R, multiplicity)
    E = []
    for c in range(k):
        for b in range(k - 1):
            E.append(((b, c), (c, b), k))
        E.append(((k - 1, c), ((c + 1) % k, k - 1), k))
    E.remove(((k - 1, 0), (1, k - 1), k)); E.remove(((0, 2), (2, 0), k))
    E += [((k - 1, 0), (1, k - 1), k - 1), ((k - 1, 0), (2, 0), 1),
          ((0, 2), (2, 0), k - 1), ((0, 2), (1, k - 1), 1)]
    cntL, cntR, pi = {}, {}, {}
    for L, R, mult in E:
        for _ in range(mult):
            a = cntL.get(L, 0); cntL[L] = a + 1
            f = cntR.get(R, 0); cntR[R] = f + 1
            pi[(a,) + L] = R + (f,)
    W = list(itertools.product(range(k), repeat=3))
    assert sorted(pi) == W and sorted(pi.values()) == W, "not a permutation"
    return pi

def main():
    out = []
    for k in (3, 4):
        pi = paper_perm(k)
        r5, r6 = routable(pi, k, 5), routable(pi, k, 6)
        out.append(f"k={k}: paper permutation routable in 5 steps: {r5}; in 6 steps: {r6}")
    W2 = list(itertools.product(range(2), repeat=3))
    bad = sum(not routable(dict(zip(W2, p)), 2, 5) for p in itertools.permutations(W2))
    out.append(f"k=2: permutations of A^3 not routable in 5 steps: {bad} of 40320")
    random.seed(1); W3 = list(itertools.product(range(3), repeat=3)); fails6 = 0; fails5 = 0
    for _ in range(200):
        p = W3[:]; random.shuffle(p); pi = dict(zip(W3, p))
        fails6 += not routable(pi, 3, 6); fails5 += not routable(pi, 3, 5)
    out.append(f"k=3: 200 random permutations: not routable in 6 steps: {fails6}; not routable in 5 steps: {fails5}")
    print("\n".join(out))


if __name__ == "__main__":
    main()
