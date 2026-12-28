# Jarden (AIM H10 Question 36): forms f_1..f_n of degree d in m variables with only the trivial common zero.
# Check dim C[x]/(f - b) <= dim C[x]/(f) <= d^m on random examples (exact Groebner bases over Q), and sharpness for x_i^d.
import sympy as sp, random, itertools
random.seed(7)
def qdim(G, xs):
    # dimension of Q[x]/(G) from a Groebner basis: count standard monomials (finite iff each variable has a pure power leader)
    lead = [sp.Poly(g, *xs).monoms(order='grevlex')[0] for g in G.exprs]
    bound = [None]*len(xs)
    for L in lead:
        nz = [i for i, e in enumerate(L) if e > 0]
        if len(nz) == 1: bound[nz[0]] = min(L[nz[0]], bound[nz[0]] or 10**9)
    if None in bound: return None
    return sum(1 for e in itertools.product(*[range(b) for b in bound]) if not any(all(e[i] >= L[i] for i in range(len(xs))) for L in lead))
rows = []
for m, d, n in [(2, 2, 2), (2, 3, 2), (2, 2, 3), (3, 2, 3), (2, 4, 2), (3, 2, 4), (2, 3, 3)]:
    xs = sp.symbols('x0:%d' % m)
    mons = [sp.Mul(*[x**e for x, e in zip(xs, E)]) for E in itertools.product(range(d + 1), repeat=m) if sum(E) == d]
    for trial in range(3):
        F = [sum(random.randint(-3, 3)*mo for mo in mons) for _ in range(n)]
        GI = sp.groebner(F, *xs, order='grevlex'); dI = qdim(GI, xs)
        if dI is None: continue                       # common nontrivial zero: skip
        b = [random.randint(-5, 5) for _ in range(n)]
        GJ = sp.groebner([f - bb for f, bb in zip(F, b)], *xs, order='grevlex'); dJ = qdim(GJ, xs)
        dJ = 0 if GJ.exprs == [1] else dJ
        rows.append((m, d, n, dJ, dI, d**m)); assert dJ <= dI <= d**m
for r in rows: print("m=%d d=%d n=%d: dim R/(f-b) = %s <= dim R/I = %s <= d^m = %d" % r)
# sharpness: f_i = x_i^d, fibre over (1,...,1) has d^m distinct points
for m, d in [(2, 2), (2, 3), (3, 2)]:
    xs = sp.symbols('x0:%d' % m)
    sols = sp.solve([x**d - 1 for x in xs], xs, dict=True)
    print(f"x_i^{d} - 1, m={m}: {len(sols)} distinct points = d^m = {d**m}")
