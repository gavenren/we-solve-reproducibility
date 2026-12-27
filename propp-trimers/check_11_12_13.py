# Independent brute-force check of the published solutions of Propp's Problems 11, 12, 13 (type-112 tilings).
import sys, time
sys.path.insert(0, '/home/user/we-solve-reproducibility/propp-trimers')
from count import count
from math import factorial as F, prod
def schroeder(n):
    S = [1]
    for m in range(1, n+1): S.append(S[-1] + sum(S[k]*S[m-1-k] for k in range(m)))
    return S
def bcl_33(n):   # Byun-Ciucu-Lee (3.3): M(TAD'_{2n-1}) = number of type-112 tilings of the (3n-1,3n)-benzel
    num = 2**(n*n - 1) * prod(F(4*i+2) for i in range(n)) * prod(F(4*i+3) for i in range(n-1))
    den = prod(F(n+2*i+1) for i in range(n)) * prod(F(n+2*i+1) for i in range(n-1))
    assert num % den == 0; return num // den
S = schroeder(12)
t0 = time.time()
print("Problem 12: T112(n+2, 2n+1) vs large Schroeder S_n (DFLPY Prop. 3.3)")
for n in range(1, 10):
    v = count(n+2, 2*n+1, 2); print(f"  n={n}: count {v}, S_n {S[n]}  {'OK' if v == S[n] else 'MISMATCH'}  ({time.time()-t0:.0f}s)", flush=True)
print("Problem 13: T112(n+2, 2n) vs S_n - S_{n-1} (royal paths, DFLPY Prop. 3.4)")
for n in range(1, 10):
    v = count(n+2, 2*n, 2); print(f"  n={n}: count {v}, S_n-S_n-1 {S[n]-S[n-1]}  {'OK' if v == S[n]-S[n-1] else 'MISMATCH'}  ({time.time()-t0:.0f}s)", flush=True)
print("Problem 11: T112(3n-1, 3n) vs Byun-Ciucu-Lee (3.3)")
for n in range(1, 7):
    v = count(3*n-1, 3*n, 2); f = bcl_33(n)
    from sympy import factorint
    pf = max(factorint(v)) if v > 1 else 1
    print(f"  n={n}: count {v}, formula {f}  {'OK' if v == f else 'MISMATCH'}; largest prime factor {pf} (< 4n = {4*n}: {pf < 4*n})  ({time.time()-t0:.0f}s)", flush=True)
