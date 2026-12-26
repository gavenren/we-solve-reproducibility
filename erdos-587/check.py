"""Checks for Chen, arXiv:2612.28998 (Erdos #587, subset sums avoiding squares).

1. L(b,q) = least n>=1 with b*n a square mod q.  Verify 21*L^2 <= 80*q for all
   q <= QMAX and all b coprime to q (Chen, Lemma 19), with equality only at
   (q,b) = (1680,-1).
   (Chen states uniqueness up to the square class of b.)
2. L(-1,1680) = 80.
3. Chen's lower-bound construction (end of Section 3): for a prime d > 1,
   A = {d(1680 d i - 1) : 1 <= i < 80 d}.  Confirm with an exact subset-sum bitset for
   d = 2, 3 that no nonempty subset sums to a square.
"""
import sys
from math import gcd, isqrt
QMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6000
LMAX = 12

def L(b, q, sq):
    for n in range(1, q + 1):
        if sq[(b * n) % q]:
            return n

worst = (0, None)
eq = []
for q in range(1, QMAX + 1):
    sq = bytearray(q)
    for x in range(q):
        sq[x * x % q] = 1
    for b in range(q):
        if gcd(b, q) != 1:
            continue
        l = L(b, q, sq)
        r = 21 * l * l / (80 * q)
        if r > worst[0]:
            worst = (r, (q, b, l))
        if 21 * l * l == 80 * q:
            eq.append((q, b, l))
        assert 21 * l * l <= 80 * q, (q, b, l)
print(f"[1] q<={QMAX}: max 21L^2/(80q) = {worst[0]:.6f} at (q,b,L)={worst[1]}; equality cases {eq}")

sq = bytearray(1680)
for x in range(1680):
    sq[x * x % 1680] = 1
print(f"[2] L(-1,1680) = {L(1679, 1680, sq)}; equality classes b above, divided by -1, are squares mod 1680: "
      f"{all(sq[(-b) % 1680] or any(sq[(-b*u*u)%1680] for u in range(1680) if gcd(u,1680)==1) for _, b, _ in eq)}")

q, b0, Lq = 1680, -1, 80
for d in (2, 3):  # prime d > |b|; Chen's construction A = {d(q d i + b) : 1 <= i < d L}
    A = [d * (q * d * i + b0) for i in range(1, d * Lq)]
    m, N = len(A), A[-1]
    S = 1  # bit s set <=> s is a subset sum (including empty sum 0)
    for a in A:
        S |= S << a
    tot = sum(A)
    bad = [x * x for x in range(1, isqrt(tot) + 1) if (S >> (x * x)) & 1]
    print(f"[3] d={d}: |A|={m}, max={N}, |A|^3/max={m**3/N:.4f} (80/21={80/21:.4f}); squares among nonempty subset sums: {len(bad)}")
