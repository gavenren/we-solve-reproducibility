"""Erdos #985: least prime primitive root g^(p) < p for every odd prime p.
(a) exact check for all odd primes p <= 2791 (the range not covered by McGown-Trevino-Trudgian);
(b) unconditional sanity check of the MTT16 GRH bound g^(p) < sqrt(p) - 2 for 2791 < p <= 10^6."""
import math
N = 10**6
sieve = bytearray([1]) * (N + 1); sieve[0] = sieve[1] = 0
for i in range(2, int(N**0.5) + 1):
    if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
primes = [i for i in range(N + 1) if sieve[i]]
spf = list(range(N + 1))
for p in primes:
    if p * p > N: break
    for m in range(p * p, N + 1, p):
        if spf[m] == m: spf[m] = p
def factors(n):
    s = set()
    while n > 1: s.add(spf[n]); n //= spf[n]
    return s
def least_prime_root(p):
    fs = factors(p - 1)
    for q in primes:
        if q >= p: return None
        if all(pow(q, (p - 1) // f, p) != 1 for f in fs): return q
small = [p for p in primes if 2 < p <= 2791]
vals = {p: least_prime_root(p) for p in small}
assert all(v is not None for v in vals.values())
mx = max(vals.values()); arg = [p for p in small if vals[p] == mx]
print(f"(a) {len(small)} odd primes p <= 2791: every one has a prime primitive root q < p; max g^(p) = {mx} at p = {arg}")
print(f"    p=2791: g^ = {vals[2791]}, sqrt(p)-2 = {math.sqrt(2791)-2:.3f} (MTT bound fails here, as expected)")
worst = 0; cnt = 0
for p in primes:
    if p <= 2791: continue
    g = least_prime_root(p); cnt += 1
    assert g is not None and g < math.sqrt(p) - 2, (p, g)
    worst = max(worst, g / (math.sqrt(p) - 2))
print(f"(b) {cnt} primes 2791 < p <= 10^6: g^(p) < sqrt(p)-2 in every case; max ratio g^/(sqrt(p)-2) = {worst:.4f}")
