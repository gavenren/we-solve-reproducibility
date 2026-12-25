"""Checks for ECON-C72-131-A1/A2 (expected polynomial exact Nash computation, fixed finite laws).

1. Monte Carlo: P(no pure Nash equilibrium) <= P(no jointly maximal cell) = (1-q)^(n^2)
   for a few finite laws; pure equilibria detected exactly by the column-max / row-max rule.
2. Exact-rational support enumeration on random small games with ties (degenerate inputs),
   using Fraction arithmetic: enumerate support pairs, solve the feasibility systems by
   enumerating basic solutions, and verify the returned pair is an exact equilibrium.
3. The constant exp((log 4)^2/(4q)) from completing the square.
"""
import itertools, math, random
from fractions import Fraction as F

def pure_ne(A, B):
    n = len(A)
    cm = [max(A[i][j] for i in range(n)) for j in range(n)]
    rm = [max(B[i][j] for j in range(n)) for i in range(n)]
    return [(i, j) for i in range(n) for j in range(n) if A[i][j] == cm[j] and B[i][j] == rm[i]]

random.seed(7)
laws = {"Bernoulli(1/2) both": ([0, 1], [F(1, 2), F(1, 2)], [0, 1], [F(1, 2), F(1, 2)]),
        "{0,1/2,1} w.p. (1/2,1/3,1/6) vs Bernoulli(1/4)": ([0, F(1, 2), 1], [F(1, 2), F(1, 3), F(1, 6)], [0, 1], [F(3, 4), F(1, 4)])}
def draw(sup, pr):
    r = random.random(); acc = 0
    for s, p in zip(sup, pr):
        acc += p
        if r < acc: return F(s)
    return F(sup[-1])
for name, (sa, pa, sb, pb) in laws.items():
    q = float(pa[-1]*pb[-1])
    for n in [1, 2, 3, 4, 6]:
        trials = 40000; nopure = 0; nojoint = 0
        for _ in range(trials):
            A = [[draw(sa, pa) for _ in range(n)] for _ in range(n)]
            B = [[draw(sb, pb) for _ in range(n)] for _ in range(n)]
            if not pure_ne(A, B): nopure += 1
            if not any(A[i][j] == max(sa) and B[i][j] == max(sb) for i in range(n) for j in range(n)): nojoint += 1
        print(f"{name}, n={n}: P(no pure NE)~{nopure/trials:.4f} <= P(no joint max)~{nojoint/trials:.4f} vs (1-q)^(n^2)={(1-q)**(n*n):.4f}")
    print(f"   constant exp((log4)^2/(4q)) = {math.exp(math.log(4)**2/(4*q)):.3f}")

# 2. exact support enumeration (feasibility by basic solutions of small systems)
def solve(M, rhs):
    """exact Gaussian elimination; returns one solution (free vars = 0) or None"""
    M = [row[:] + [r] for row, r in zip(M, rhs)]; m = len(M); k = len(M[0]) - 1
    piv = []; r = 0
    for c in range(k):
        p = next((i for i in range(r, m) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        M[r] = [x / M[r][c] for x in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                M[i] = [a - M[i][c]*b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    if any(all(x == 0 for x in row[:-1]) and row[-1] != 0 for row in M): return None
    sol = [F(0)]*k
    for i, c in enumerate(piv): sol[c] = M[i][-1]
    return sol
def feasible(A, I, J):
    """find y>=0 on J, sum 1, (Ay)_i=v on I, <=v off I; search over subsets of J as positive support"""
    n = len(A)
    for size in range(1, len(J)+1):
        for S in itertools.combinations(J, size):
            # unknowns y_S, v ; equations: (Ay)_i - v = 0 for i in I, sum y = 1
            M = [[A[i][j] for j in S] + [F(-1)] for i in I] + [[F(1)]*len(S) + [F(0)]]
            rhs = [F(0)]*len(I) + [F(1)]
            s = solve(M, rhs)
            if s is None: continue
            y = dict(zip(S, s[:-1])); v = s[-1]
            if any(val < 0 for val in y.values()): continue
            Ay = [sum(A[i][j]*y.get(j, 0) for j in range(n)) for i in range(n)]
            if all(Ay[i] == v for i in I) and all(Ay[i] <= v for i in range(n)):
                return [y.get(j, F(0)) for j in range(n)]
    return None
def support_enum(A, B):
    n = len(A); BT = [list(r) for r in zip(*B)]
    for I in itertools.chain.from_iterable(itertools.combinations(range(n), k) for k in range(1, n+1)):
        for J in itertools.chain.from_iterable(itertools.combinations(range(n), k) for k in range(1, n+1)):
            y = feasible(A, I, J)
            if y is None: continue
            x = feasible(BT, J, I)
            if x is None: continue
            return x, y
    return None
def is_ne(A, B, x, y):
    n = len(A)
    Ay = [sum(A[i][j]*y[j] for j in range(n)) for i in range(n)]
    xB = [sum(x[i]*B[i][j] for i in range(n)) for j in range(n)]
    return (sum(x[i]*Ay[i] for i in range(n)) == max(Ay) and sum(xB[j]*y[j] for j in range(n)) == max(xB)
            and min(x) >= 0 and min(y) >= 0 and sum(x) == 1 and sum(y) == 1)
cnt = 0; nopure = 0
for _ in range(400):
    n = random.choice([2, 3])
    A = [[F(random.choice([0, 1, 2])) for _ in range(n)] for _ in range(n)]
    B = [[F(random.choice([0, 1, 2])) for _ in range(n)] for _ in range(n)]
    out = support_enum(A, B)
    assert out is not None and is_ne(A, B, *out), (A, B, out)
    cnt += 1; nopure += (not pure_ne(A, B))
print(f"2. support enumeration returned an exact equilibrium on all {cnt} random degenerate games ({nopure} without pure NE)")
