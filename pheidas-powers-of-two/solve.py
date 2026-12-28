# Decide / describe { n in N0^m : P(2^n1,...,2^nm) = 0 } for P in Z[X1..Xm] by branching on the two terms of
# least 2-adic size (AIM 2005 "Extensions of Hilbert's tenth problem", Question 8, Pheidas).
# Each accepted leaf is a conjunction of linear equalities/inequalities in n; their union is exactly the zero set.
# Test: compare the union with brute force on a box [0,B]^m for many random and structured polynomials.
import itertools, random
def v2(c):
    v = 0
    while c % 2 == 0: c //= 2; v += 1
    return v, c
def terms_of(P):            # P: dict exponent-tuple -> nonzero int; term = (odd u, affine L as (const, coeffs))
    out = []
    for e, c in P.items():
        v, u = v2(c); out.append((u, (v, tuple(e))))
    return out
def sub(L1, L2): return (L1[0] - L2[0], tuple(a - b for a, b in zip(L1[1], L2[1])))
def leaves(terms, cons, acc):
    if not terms: acc.append(cons); return
    if len(terms) == 1: return
    for i, j in itertools.combinations(range(len(terms)), 2):
        (ui, Li), (uj, Lj) = terms[i], terms[j]
        new = cons + [('eq', sub(Li, Lj))] + [('ge', sub(terms[k][1], Li)) for k in range(len(terms)) if k not in (i, j)]
        rest = [terms[k] for k in range(len(terms)) if k not in (i, j)]
        s = ui + uj
        if s != 0:
            v, u = v2(s); rest = rest + [(u, (Li[0] + v, Li[1]))]
        leaves(rest, new, acc)
def holds(cons, n):
    for typ, (c, a) in cons:
        val = c + sum(x*y for x, y in zip(a, n))
        if (typ == 'eq' and val != 0) or (typ == 'ge' and val < 0): return False
    return True
def check(P, m, B):
    acc = []; leaves(terms_of(P), [], acc)
    bad = 0; nz = 0
    for n in itertools.product(range(B + 1), repeat=m):
        truth = sum(c * 2**sum(e*x for e, x in zip(ex, n)) for ex, c in P.items()) == 0
        pred = any(holds(cons, n) for cons in acc)
        bad += truth != pred; nz += truth
    return bad, nz, len(acc)
random.seed(1)
tests = []
# structured examples with many solutions
tests += [({(1, 0, 0): 1, (0, 1, 0): 1, (0, 0, 1): -2}, 3),    # 2^a + 2^b = 2^(c+1)
          ({(2, 0): 1, (0, 1): -1}, 2),                         # 4^a = 2^b
          ({(1, 0, 0): 3, (0, 1, 0): -1, (0, 0, 1): -2}, 3),    # 3*2^a = 2^b + 2^(c+1)
          ({(1, 0, 0): 1, (0, 1, 0): 1, (0, 0, 1): 1, (0, 0, 0): -7}, 3),
          ({(1, 1): 1, (2, 0): -1, (0, 0): 0} if False else {(1, 1): 1, (2, 0): -1}, 2),
          ({(1, 0, 0): 1, (0, 1, 0): 1, (0, 0, 1): -1, (0, 0, 0): -1}, 3),
          ({(1, 0): 5, (0, 1): -3, (0, 0): -2}, 2)]
for _ in range(300):
    m = random.randint(1, 3)
    P = {}
    for _ in range(random.randint(2, 5)):
        e = tuple(random.randint(0, 2) for _ in range(m)); P[e] = P.get(e, 0) + random.choice([-1, 1]) * random.choice([1, 1, 2, 3, 4, 5, 6, 8])
    P = {e: c for e, c in P.items() if c != 0}
    if P: tests.append((P, m))
tot_bad = 0; tot_zero = 0; withsol = 0
for P, m in tests:
    B = {1: 40, 2: 14, 3: 8}[m]
    bad, nz, nl = check(P, m, B); tot_bad += bad; tot_zero += nz; withsol += nz > 0
print(f"{len(tests)} polynomials, box sizes 41 / 15^2 / 9^3: mismatches = {tot_bad}; zeros found by brute force = {tot_zero} (in {withsol} polynomials)")
# (a) dropping the minimality inequalities L_i <= L_k keeps the answer exact: they only prune branches
_holds = holds
def holds(cons, n): return _holds([c for c in cons if c[0] == 'eq'], n)
print("variant without minimality inequalities: mismatches =", sum(check(P, m, {1: 40, 2: 14, 3: 8}[m])[0] for P, m in tests))
# (b) negative control: also drop the pairing equalities L_i = L_j; the test must catch this
def holds(cons, n): return True
print("negative control (no constraints at all): mismatches =", sum(check(P, m, {1: 40, 2: 14, 3: 8}[m])[0] for P, m in tests))
