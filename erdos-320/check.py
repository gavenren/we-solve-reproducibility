"""Erdős #320: recompute S(N) = #{sum_{n in A} 1/n : A ⊆ [N]} exactly by brute force
(all sums scaled by L = lcm(1..NMAX), held as sorted numpy int64 arrays) and compare with
the table S(0..83) used as a finite input (axiom) by Kominers–Neu's Lean formalisation
(joachimneu/distinct-reciprocal-subset-sums, ComputationalCertificates/S_table_0_83.txt)
and with BGMS25 / OEIS A072207."""
import sys, numpy as np
from math import lcm
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 30
table = [int(x) for x in open(sys.argv[2]).read().split()] if len(sys.argv) > 2 else None
L = 1
for n in range(1, NMAX+1): L = lcm(L, n)
assert L * sum(1/n for n in range(1, NMAX+1)) < 2**62
a = np.zeros(1, dtype=np.int64)
out = [1]
for n in range(1, NMAX+1):
    a = np.union1d(a, a + L//n)
    out.append(len(a))
    ok = '' if table is None else ('OK' if table[n] == len(a) else 'MISMATCH table=%d' % table[n])
    print(n, len(a), ok, flush=True)
if table: assert out == table[:NMAX+1]; print("S(0..%d) agree with the table" % NMAX)
