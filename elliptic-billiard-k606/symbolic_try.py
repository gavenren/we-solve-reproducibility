# Fully symbolic attempt (a and X symbolic) of the denominator-free k606 N=3 identity, reusing prove_k606_n3.py.
import sys
src = open('prove_k606_n3.py').read().split("def issq(q):")[0]
exec(src)
import time
t1 = time.time()
Fr.red = staticmethod(make_red(REL_))
AVAL = av; ATOMS = (D_, An_, Bn_, x_, y_)
lhs, rhs, P, A, B = build(Fr, lambda p: Fr(p), Fr(flint.fmpq(1, 2)))
print("built", time.time() - t1, "s; sizes", len(lhs.n.monoms()), len(lhs.d.monoms()), len(rhs.n.monoms()), len(rhs.d.monoms()), flush=True)
n1, n2 = lhs.n, rhs.n
g = lhs.d.gcd(rhs.d); q1, q2 = lhs.d / g, rhs.d / g
iS, iY, iX, ia = 0, 1, 4, 5
def wX(p): return max(e[iX] + e[iY] + e[iS] for e in p.monoms())
W = max(wX(n1) + wX(q2), wX(n2) + wX(q1))
print("X-weight bound of the cancelled cross numerator:", W, flush=True)
