"""Admissible primes p (p = 2 or p = 1 mod 4) up to 10^5: canonical z = a+bi (a >= b >= 0) with |z|^2 = p, and
whether Goerner's Theorem 8.2 hypothesis (a+b >= 9 or a >= 6) holds."""
from sympy import primerange
bad = []
for p in [2] + [q for q in primerange(3, 10**5) if q % 4 == 1]:
    a, b = next((a, b) for a in range(int(p**.5) + 1) for b in range(a + 1) if a*a + b*b == p)
    if not (a + b >= 9 or a >= 6): bad.append((p, f"{a}+{b}i"))
print("admissible primes <= 1e5 NOT covered by Theorem 8.2:", bad)
