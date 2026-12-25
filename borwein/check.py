"""Exact check of the sign patterns proved in Ma Yicen, arXiv:2610.01156, Theorem 1.1, for small n:
  Third Borwein: S_n(q) = prod_{j<=n} prod_{s=1..4} (1 - q^{5j-s}); coefficients >= 0 at d = 0 mod 5, <= 0 otherwise.
  Cubic Borwein: P_n(q)^3 = prod_{j<=n} (1 - q^{3j-2})^3 (1 - q^{3j-1})^3; >= 0 at d = 0 mod 3, <= 0 otherwise.
Also the Second Borwein conjecture (square of the Borwein polynomial). Exact integer arithmetic, products built incrementally in n (the paper verifies n <= 1749 and n <= 500)."""
import sys
def run(N, mod, factors):
    c = [1]; bad = []
    for n in range(1, N + 1):
        for k in factors(n):
            c += [0] * k
            for d in range(len(c) - 1, k - 1, -1): c[d] -= c[d - k]
        while c and c[-1] == 0: c.pop()
        viol = [d for d, a in enumerate(c) if (a < 0 if d % mod == 0 else a > 0)]
        if viol: bad.append((n, viol[:5]))
    return bad, max(abs(a) for a in c)
NT, NC = int(sys.argv[1]) if len(sys.argv) > 1 else 40, int(sys.argv[2]) if len(sys.argv) > 2 else 60
b, m = run(NT, 5, lambda n: [5 * n - s for s in range(1, 5)])
print(f'Third Borwein, n = 1..{NT}: violations {b if b else "none"}; largest |coefficient| at n={NT}: about 10^{len(str(m))-1}')
b, m = run(NC, 3, lambda n: [3 * n - 2] * 2 + [3 * n - 1] * 2)
print(f'Second Borwein (square, Wang-Krattenthaler 2022), n = 1..{NC}: violations {b if b else "none"}; largest |coefficient| at n={NC}: about 10^{len(str(m))-1}')
b, m = run(NC, 3, lambda n: [3 * n - 2] * 3 + [3 * n - 1] * 3)
print(f'Cubic Borwein, n = 1..{NC}: violations {b if b else "none"}; largest |coefficient| at n={NC}: about 10^{len(str(m))-1}')
