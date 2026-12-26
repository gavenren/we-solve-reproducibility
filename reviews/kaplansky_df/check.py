"""Small exact checks for Jaikin-Zapirain, arXiv:2611.08268v1.

1. Lemma 4.6: for prime q, Pi = F_q^2, J with no eigenvector, the lines
   f_gamma = {o + x + gamma(Jx) delta : gamma(x) = 1} (gamma != 0), together
   with the axis o + d, partition F_q^3, and every f_gamma is a full line whose
   direction has nonzero projection onto Pi.
2. Lemma 4.8 at concrete sizes: for q = 2^h, 3^h (q <= 64) find a prime
   l = -1 mod q with q^100 < l <= 2 q^100 (the lemma is asymptotic; this only
   shows the conditions are met in practice), and check D = l + 1 < q^101.
Primality is sympy isprime (BPSW; probable primes at this size).
"""
from itertools import product
from sympy import isprime, nextprime

def lemma46(q):
    # J: companion matrix of an irreducible x^2 - t x - n over F_q
    for t, n in product(range(q), repeat=2):
        if all((x * x - t * x - n) % q for x in range(q)):
            break
    J = lambda x: (n * x[1] % q, (x[0] + t * x[1]) % q)  # acts on column (x0,x1)
    cover = {}
    funcs = [(g0, g1) for g0 in range(q) for g1 in range(q) if (g0, g1) != (0, 0)]
    for g in funcs:
        gam = lambda x: (g[0] * x[0] + g[1] * x[1]) % q
        pts = []
        for x in product(range(q), repeat=2):
            if gam(x) == 1:
                pts.append((x[0], x[1], gam(J(x))))
        assert len(pts) == q
        # collinear and direction projects nontrivially onto Pi
        p0 = pts[0]
        dirs = {tuple((a - b) % q for a, b in zip(p, p0)) for p in pts[1:]}
        d1 = next(iter(dirs))
        assert d1[:2] != (0, 0)
        for d in dirs:
            assert any(all((c * a - b) % q == 0 for a, b in zip(d1, d)) for c in range(1, q))
        for p in pts:
            assert p not in cover, "point on two lines"
            cover[p] = g
    for z in range(q):
        assert (0, 0, z) not in cover
        cover[(0, 0, z)] = "axis"
    assert len(cover) == q ** 3
    return len(funcs) + 1

for q in [3, 5, 7, 11, 13]:
    print(f"Lemma 4.6 q={q}: partition into {lemma46(q)} lines OK")

for p in [2, 3]:
    for h in range(2, 7):
        q = p ** h
        if q > 64 or q < 4:
            continue
        lo = q ** 100
        l = lo - 1 + q  # smallest number > lo congruent to -1 mod q is lo + q - 1
        while not isprime(l):
            l += q
        assert lo < l <= 2 * lo and l % q == q - 1 and l % 2 == 1 and l != p
        D = l + 1
        assert D % q == 0 and lo < D < q ** 101
        print(f"Lemma 4.8 q={q}: l = q^100 + {l - lo} is prime, D=l+1 in (q^100, q^101)")

# Lemmas 3.4 and 3.5 for small prime q (F_q = {0,...,q-1}, enumeration a_i = i)
import random
from itertools import combinations_with_replacement
from sympy import Matrix, GF
def monos(n, deg):
    return [e for e in product(range(deg + 1), repeat=n) if sum(e) <= deg]
def ev(e, v, q):
    r = 1
    for a, b in zip(v, e):
        r = r * pow(a, b, q) % q
    return r
random.seed(1)
for q in [3, 5, 7]:
    for n in [2, 3]:
        M = monos(n, q - 2)
        pts = list(product(range(q), repeat=n))
        # Lemma 3.4: every monomial of degree <= q-2 sums to 0 on every affine line
        for _ in range(200):
            o = tuple(random.randrange(q) for _ in range(n))
            d = tuple(random.randrange(q) for _ in range(n))
            if not any(d):
                continue
            line = [tuple((a + t * b) % q for a, b in zip(o, d)) for t in range(q)]
            for e in M:
                assert sum(ev(e, v, q) for v in line) % q == 0
        # control: degree q-1 fails on some line
        e = (q - 1,) + (0,) * (n - 1)
        assert sum(ev(e, (t,) + (0,) * (n - 1), q) for t in range(q)) % q != 0
        # Lemma 3.5: evaluation of degree <= d polys on S is a bijection, d = floor((q-2)/2)
        dd = (q - 2) // 2
        S = [v for v in pts if sum(v) <= dd]
        Md = monos(n, dd)
        assert len(S) == len(Md)
        A = Matrix([[ev(e, v, q) for e in Md] for v in S])
        assert A.det() % q != 0
        print(f"Lemmas 3.4/3.5 q={q} n={n}: OK (|S|={len(S)})")
print("all checks passed")
