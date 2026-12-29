# Check the interpolation construction for Frantzikinakis Problem 13, case a(n) = 2^n.
# For a 0/1 sequence beta_n (n = 0..N-1) we build
#   phi(m) = G1(m) F(m*th_even) + G2(m) F(m*th_odd)
# where G1, G2 are continuous functions on R/3Z with G1 = 1 at m = 1 mod 3 and 0 at the other
# residues, and G2 = 1 at m = 2 mod 3 and 0 at the other residues. th_even has base-4 digits
# 1 + beta_{2k}, th_odd = (base-4 number with digits 1 + beta_{2k+1}) / 2. F is continuous on
# R/Z: 0 on [1/4, 11/24], 1 on [13/24, 3/4], linear in between, extended continuously with values
# in [0, 1]. We then verify phi(2^n) = beta_n for all n < N, using exact rationals (truncated
# digit expansions, with a tail bound).
from fractions import Fraction as Fr
import random
random.seed(1)
N = 60
beta = [random.randint(0, 1) for _ in range(N)]
K = N  # number of base-4 digits kept; the tail changes 4^k*theta by at most 2*4^(k-K)/3
def base4(digs):
    return sum(Fr(d, 4**(i + 1)) for i, d in enumerate(digs))
th_even = base4([1 + beta[2*k] for k in range(K) if 2*k < N] + [1] * K)
th_odd = base4([1 + beta[2*k + 1] for k in range(K) if 2*k + 1 < N] + [1] * K) / 2
def F(x):
    x = x % 1
    # exact digit regions are [1/3,5/12] (digit 1) and [7/12,2/3] (digit 2); the wider
    # plateaus [1/4,11/24] and [13/24,3/4] also absorb the finite truncation of the expansion
    if Fr(1, 4) <= x <= Fr(11, 24): return Fr(0)
    if Fr(13, 24) <= x <= Fr(3, 4): return Fr(1)
    if Fr(11, 24) < x < Fr(13, 24): return (x - Fr(11, 24)) * 12
    return None  # outside the coded region: must never happen at the sample points
def phi(m):
    r = m % 3
    if r == 1: return F(m * th_even)
    if r == 2: return F(m * th_odd)
    return Fr(0)
ok = all(phi(2**n) == beta[n] for n in range(N))
print('N =', N, ' phi(2^n) == beta_n for all n:', ok)
print('2^n mod 3 pattern (n=0..9):', [pow(2, n, 3) for n in range(10)])
# negative control: test against a sequence that differs from beta in one place
beta2 = beta[:]; beta2[17] ^= 1
print('negative control (beta changed at n=17) still matches:', all(phi(2**n) == beta2[n] for n in range(N)))
