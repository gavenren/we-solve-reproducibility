"""Count n <= X such that C(2n,n) and C(2n+2,n+1) have the same set of prime divisors
(Erdos #730, consecutive pairs). Since C(2n+2,n+1) = C(2n,n) * 2(2n+1)/(n+1), only
primes dividing 2(2n+1)(n+1) can change status; for those, membership is decided by
Kummer's theorem (p | C(2m,m) iff adding m+m in base p has a carry).
Cross-checked against direct factorisation for n <= 3000; compared with sqrt(X).
"""
import math, sys
from sympy import primefactors, binomial

X = int(sys.argv[1]) if len(sys.argv) > 1 else 2_000_000
M = 2*X + 4
spf = list(range(M+1))
for p in range(2, int(M**0.5)+1):
    if spf[p] == p:
        for k in range(p*p, M+1, p):
            if spf[k] == k: spf[k] = p

def pf(x):
    s = set()
    while x > 1:
        p = spf[x]; s.add(p)
        while x % p == 0: x //= p
    return s

def carry(m, p):            # does m + m have a carry in base p ?
    while m:
        if 2*(m % p) >= p: return True
        m //= p
    return False

def same(n):
    for p in pf(2) | pf(2*n+1) | pf(n+1):
        if carry(n, p) != carry(n+1, p): return False
    return True

for n in range(1, 3001):
    direct = set(primefactors(binomial(2*n, n))) == set(primefactors(binomial(2*n+2, n+1)))
    assert direct == same(n), n
print("cross-check with direct factorisation, n <= 3000: ok")

hits = []; marks = [10**k for k in range(2, 8)] + [X]
cnt = 0; mi = 0
for n in range(1, X+1):
    if same(n):
        cnt += 1
        if len(hits) < 25: hits.append(n)
    while mi < len(marks) and n == marks[mi]:
        print("X=%9d count=%6d count/sqrt(X)=%.3f" % (n, cnt, cnt/math.sqrt(n))); mi += 1
print("first n:", hits)
