# Brute-force check of the bounded base-p "factorial code" definition of r = n! mod p (record prb_12541cb3):
#  r<p and exists C<p^(n+1): Digit(C,0,1), Digit(C,n,r), and for all j<n exists u,v<p, q<=j:
#  Digit(C,j,u), Digit(C,j+1,v), (j+1)u = v + qp,  where Digit(C,j,u) <=> u<p and exists a<=C, b<p^j: C = a p^(j+1) + u p^j + b.
# Digit is evaluated literally by searching a and b (not via integer division), for small n and p.
from math import factorial
def digit(C, j, u, p):
    if u >= p: return False
    pj = p**j
    for b in range(pj):
        rest = C - u*pj - b
        if rest >= 0 and rest % (p**(j+1)) == 0 and rest // p**(j+1) <= C: return True
    return False
def defines(n, p, r):
    if r >= p: return False
    for C in range(p**(n+1)):
        if not (digit(C, 0, 1, p) and digit(C, n, r, p)): continue
        ok = True
        for j in range(n):
            if not any(digit(C, j, u, p) and digit(C, j+1, v, p) and (j+1)*u == v + q*p
                       for u in range(p) for v in range(p) for q in range(j+1)):
                ok = False; break
        if ok: return True
    return False
bad = 0; cases = 0
for p in range(2, 8):
    for n in range(0, 5 if p <= 5 else 4):
        rs = [r for r in range(p + 2) if defines(n, p, r)]
        cases += 1
        if rs != [factorial(n) % p]: bad += 1; print("MISMATCH", n, p, rs)
print(f"checked {cases} (n,p) pairs with 2<=p<=7 (primes and composites), r in 0..p+1: mismatches = {bad}")
