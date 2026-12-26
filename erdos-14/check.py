"""Checks for Kruer-Kohlmeyer, 'A uniform square-root lower bound for non-unique sums
and a resolution of Erdos problem 14' (13 Sept 2026).

1. Lemma 3.1 (triple-sum identity 3H_n + 3B_n = n(K_n + g(n))) at every clean target
   n <= X, for random sets A and for greedy 'unique-sum' sets.
2. The inequality (4.1) structure: for clean n with g(n)=1, 3H+3b = n(K+1).
3. All numerical inequalities of Sections 4-6, in exact rational arithmetic at T=10^6
   (and their monotonicity in T, checked symbolically by sampling larger T).
"""
import random
from fractions import Fraction as Fr
from math import isqrt

def r_unordered(A, M):
    s = sorted(A); r = [0]*(M+1)
    for i, a in enumerate(s):
        for b in s[i:]:
            if a+b > M: break
            r[a+b] += 1
    return r

def check_identity(A, X):
    A = sorted(a for a in set(A) if a >= 0)
    S = [a for a in A if a <= X]; Sset = set(S)
    r = r_unordered(A, 2*X)
    E = {n for n in range(2*X+1) if r[n] != 1}
    notclean = {a+e for a in S for e in E}
    nclean = 0
    for n in range(X+1):
        if n in notclean: continue
        Sn = [a for a in S if a <= n]
        K, H = len(Sn), sum(Sn)
        pairs = [(a, b) for b in Sn for a in [n-2*b] if a in Sset]
        g, B = len(pairs), sum(b for a, b in pairs)
        # brute-force triple count, to check |T_n| = 2K - g as well
        T = sum(1 for a in Sn for b in Sn if (n-a-b) in Sset and n-a-b >= 0)
        assert T == 2*K - g, (n, T, K, g)
        assert 3*H + 3*B == n*(K+g), (n, H, B, K, g)
        if g == 1:
            assert 3*H + 3*pairs[0][1] == n*(K+1)
        nclean += 1
    return nclean

random.seed(1)
tot = 0
for trial in range(300):
    X = random.randint(20, 160)
    p = random.choice([0.05, 0.1, 0.2, 0.3])
    A = [a for a in range(X+1) if random.random() < p] + random.sample(range(X+1), 2)
    tot += check_identity(A, X)
# sets with many clean targets: {0,1} plus greedy additions keeping r <= 1 where possible
def greedy(limit, seed):
    rnd = random.Random(seed); A = [0, 1]
    for c in range(2, limit+1):
        if rnd.random() < 0.5: continue
        sums = {a+b for i, a in enumerate(A) for b in A[i:]}
        new = [a+c for a in A] + [2*c]
        if len(set(new)) == len(new) and not (set(new) & sums):
            A.append(c)
    return A
for seed in range(20):
    A = greedy(200, seed); tot += check_identity(A, 200)
print("Lemma 3.1 identity and |T_n| = 2K-g: OK on", tot, "clean targets")

# Section 4-6 arithmetic, exact
def arith(T):
    T = Fr(T); X = T**4
    # Lemma 2.2: K+1 < T^2/32 would give T^4/1000 < T^4/1024 + T^2/1000
    assert not (X/1000 < (T**2/32)**2 + T**2/1000)
    # Lemma 4.1: 4*floor(3X/q)+2 <= 384T^2+2 <= (20T)^2 with q >= T^2/32
    assert 4*(3*X/(T**2/32)) + 2 <= (20*T)**2
    # Prop 4.2
    lhs = T**4 + 1000 + 3*T**4 + (3*T**2+1)*(1000 + T**2 + 20000*T)
    assert lhs == 7*T**4 + 60000*T**3 + 3001*T**2 + 20000*T + 2000
    assert lhs <= 10*T**4
    # Lemma 5.1
    z = 1 - 4/X
    assert 2/(1-z) == X/2
    assert X/2 + Fr(3, 1000)*X <= Fr(51, 100)*X
    assert 2/(1-z**2) == X/4 + X/(2*(X-2)) and X/(2*(X-2)) <= 1
    assert X/4 + 1 + Fr(3, 1000)*X <= Fr(26, 100)*X
    assert Fr(51*26, 100**2) < Fr(37, 100)**2
    # Lemma 5.2: 2X/5 - 2X/100 = 19X/50 > 37X/100
    assert Fr(2, 5)*X - Fr(2, 100)*X == Fr(19, 50)*X > Fr(37, 100)*X
    # Thm 1.1: N < 2(T+1)^4 <= 32 T^4, sqrt(N) < 6T^2, T^2/1000 - 1 >= T^2/2000 > 6T^2/12000
    assert 2*(T+1)**4 <= 32*T**4 and 32 < 36
    assert T**2/1000 - 1 >= T**2/2000 and T**2/2000 >= 6*T**2/12000
for T in [10**6, 10**6+1, 2*10**6, 10**7, 10**9]:
    arith(T)
# Bernoulli step z^X <= 1/5 at z = 1-4/X: check numerically for X = T^4 range via log
import math
for X in [10**24, 10**30]:
    assert X*math.log1p(-4/X) <= math.log(1/5)
# threshold: T = floor((N/2)^(1/4)) >= 10^6 when N >= 2*10^24
N = 2*10**24; T = isqrt(isqrt(N//2))
assert T == 10**6
print("Sections 4-6 inequalities: OK (exact, T in {1e6, 1e6+1, 2e6, 1e7, 1e9})")

