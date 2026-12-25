"""Exact check of the complex half of Bandeira-Kennedy-Singer Conjecture 8:
alpha_C(d) = d^{-3/2} E Tr W^{1/2}, W = X^*X with X a d x d complex Ginibre matrix
(E|X_ij|^2 = 1), i.e. the Laguerre unitary ensemble with weight e^{-x}.
One-point density: K_d(x) = e^{-x} sum_{k<d} L_k(x)^2, so
E Tr W^{1/2} = sum_{k<d} sum_m c_{k,m} Gamma(m + 3/2),  L_k(x)^2 = sum_m c_{k,m} x^m,
and Gamma(m+3/2) = sqrt(pi) (2m+1)!!/2^{m+1}. Everything is an exact rational times sqrt(pi).
Usage: python3 complex_exact.py D   (checks alpha_C(d+1) < alpha_C(d) for d < D)
"""
import sys
from fractions import Fraction as F
from math import comb, factorial, sqrt, pi

def laguerre(k):  # coefficients of L_k(x) = sum_j (-1)^j C(k,j) x^j / j!
    return [F((-1)**j * comb(k, j), factorial(j)) for j in range(k+1)]

def gamma_half(m):  # Gamma(m+3/2)/sqrt(pi)
    num = 1
    for t in range(1, 2*m+2, 2): num *= t
    return F(num, 2**(m+1))

def main(D):
    S = F(0); vals = []
    for d in range(1, D+1):
        L = laguerre(d-1)
        sq = [F(0)]*(2*d-1)
        for i, a in enumerate(L):
            for j, b in enumerate(L):
                sq[i+j] += a*b
        S += sum(c*gamma_half(m) for m, c in enumerate(sq))   # E Tr W^{1/2} / sqrt(pi)
        vals.append(S)   # alpha_C(d) = sqrt(pi) * S / d^{3/2}
    ok = True
    for d in range(1, D):
        # alpha(d+1) < alpha(d)  <=>  S_{d+1}^2 d^3 < S_d^2 (d+1)^3   (exact)
        if not (vals[d]**2 * d**3 < vals[d-1]**2 * (d+1)**3):
            ok = False; print("FAILS at d =", d)
    for d in (1, 2, 3, 5, 10, 20, D):
        if d <= D: print(f"alpha_C({d}) = {sqrt(pi)*float(vals[d-1])/d**1.5:.12f}")
    print(f"strictly decreasing for 1 <= d <= {D}: {ok}; limit 8/(3 pi) = {8/(3*pi):.12f}")

if __name__ == "__main__":
    main(int(sys.argv[1]))
