"""Independent exact/high-precision check of Xu--Xu (arXiv:2612.40299), Theorem 1: counterexamples to the
Marcus--Spielman--Srivastava conjecture (Interlacing families II, Sec. 7.2) on the largest root of
mixed characteristic polynomials (MCPs) under sum A_i = I_d, tr A_i <= eps.

MCP: mu_A(x) = prod_i (1 - d/dz_i) det(x I + sum z_i A_i) |_{z=0}.
For a family of scalar matrices c_i I_n on a common block, mu = prod_i (1 - c_i d/dx) x^n.
If the family splits into groups supported on complementary diagonal blocks, the variables and
the determinant factor, so mu is the product of the blocks' MCPs.  (A brute-force symbolic check of
this formula for small d is included below.)

P_{d,eps}: floor(d/eps) copies of (eps/d) I_d plus residual (1 - (eps/d) floor(d/eps)) I_d.
Q_{d,eps} (eps = 2/(2k+1), d odd, M = (d-1)/eps): M copies of diag(I_{d-1}/M, 0), k copies of
diag(0, eps), one copy of diag(0, eps/2).
We compute both MCPs with exact rational coefficients and their largest roots to 50 digits by
Newton's method from above (valid: the polynomials are real-rooted with positive leading term).
"""
from fractions import Fraction as F
import mpmath, sympy as sp, itertools
mpmath.mp.dps = 60

def apply_ops(coeffs, ops):
    # coeffs: list, coeffs[j] = coefficient of x^j; apply prod (1 - c d/dx)
    for c in ops:
        new = coeffs[:]
        for j in range(1, len(coeffs)):
            new[j-1] -= c * j * coeffs[j]
        coeffs = new
    return coeffs

def mono(n):
    return [F(0)]*n + [F(1)]

def lmax(coeffs):
    # working precision = 50 digits + size of sum |c_j| 5^j (avoids cancellation near the root)
    big = sum(abs(c) * 5**j for j, c in enumerate(coeffs))     # bound on |terms| for 0 <= x <= 5
    mpmath.mp.dps = 50 + len(str(int(big) + 1))
    p = [mpmath.mpf(c.numerator)/c.denominator for c in coeffs]
    f  = lambda x: mpmath.polyval(p[::-1], x)
    dp = [j*p[j] for j in range(1, len(p))]
    df = lambda x: mpmath.polyval(dp[::-1], x)
    x = mpmath.mpf(5)   # above every root: MSS give lmax <= (1+sqrt(eps))^2 < 4 for eps <= 1 (asserted below)
    assert all(mpmath.diff(f, x, n) > 0 for n in range(0, 1)) and f(x) > 0
    for it in range(2000):
        step = f(x)/df(x); x -= step
        if abs(step) < mpmath.mpf(10)**-35: break
    else: raise RuntimeError('Newton did not converge: step %s dps %d deg %d' % (mpmath.nstr(step,5), mpmath.mp.dps, len(p)-1))
    return +x

def power_op(n, c, N):
    # (1 - c d/dx)^N x^n = sum_j binom(N,j) (-c)^j n!/(n-j)! x^(n-j)   (closed form)
    out = [F(0)]*(n+1); b = F(1); fall = F(1)
    for j in range(0, n+1):
        if j > N: break
        out[n-j] = b * (-c)**j * fall
        b = b * (N - j) / (j + 1); fall *= (n - j)
    return out

def mu_P(d, eps):
    N = (F(d)/eps).numerator // (F(d)/eps).denominator
    r = 1 - (eps/d)*N
    base = power_op(d, eps/d, N)
    return apply_ops(base, [r] if r else [])

def mu_Q(d, k):
    eps = F(2, 2*k+1); M = (d-1)/eps; assert M.denominator == 1; M = int(M)
    a = power_op(d-1, F(1, M), M)                  # block I_{d-1}
    b = apply_ops(mono(1), [eps]*k + [eps/2])        # 1x1 block: x - (k+1/2)eps = x - 1
    out = [F(0)]*(len(a)+len(b)-1)
    for i, u in enumerate(a):
        for j, v in enumerate(b): out[i+j] += u*v
    return out

# --- brute-force symbolic check of the MCP formulas for small odd d ---
def mcp_symbolic(mats, d):
    x = sp.symbols('x'); zs = sp.symbols('z0:%d' % len(mats))
    Mx = x*sp.eye(d) + sum((z*sp.Matrix(A) for z, A in zip(zs, mats)), sp.zeros(d))
    e = sp.expand(Mx.det())
    for z in zs: e = sp.expand(e - sp.diff(e, z))
    e = e.subs({z: 0 for z in zs})
    return sp.Poly(e, x).all_coeffs()[::-1]
assert power_op(4, F(1,3), 5) == apply_ops(mono(4), [F(1,3)]*5)
for d, k in [(3, 1), (5, 1)]:
    eps = F(2, 2*k+1); M = int((d-1)/eps)
    Qm = [sp.diag(*([sp.Rational(1, M)]*(d-1) + [0])) for _ in range(M)] + \
         [sp.diag(*([0]*(d-1) + [sp.Rational(eps.numerator, eps.denominator)])) for _ in range(k)] + \
         [sp.diag(*([0]*(d-1) + [sp.Rational(eps.numerator, 2*eps.denominator)]))]
    assert sum(Qm, sp.zeros(d)) == sp.eye(d) and all(A.trace() <= sp.Rational(eps.numerator, eps.denominator) for A in Qm)
    sym = [F(int(sp.fraction(c)[0]), int(sp.fraction(c)[1])) for c in mcp_symbolic(Qm, d)]
    assert sym == mu_Q(d, k), (d, k)
print("symbolic MCP check of the block formula for Q: ok (d=3,5; k=1)")

for k in (1, 2, 3):
    eps = F(2, 2*k+1)
    first = None; rows = []
    for d in range(3, 402, 2):
        lq, lp = lmax(mu_Q(d, k)), lmax(mu_P(d, eps))
        if lq > lp and first is None: first = d
        assert lq < 4 and lp < 4
        rows.append((d, lq, lp))
    viol = [d for d, lq, lp in rows if lq > lp]
    print(f"k={k} eps=2/{2*k+1}: Q beats P for odd d in [3,401] at {len(viol)} values; smallest d = {first}; "
          f"all odd d >= {first} up to 401: {all(lq > lp for d, lq, lp in rows if d >= (first or 10**9))}")
    for d, lq, lp in rows:
        if d in (3, first, 401) or (first and d == first - 2):
            print(f"   d={d}: lmax(mu_Q) = {mpmath.nstr(lq, 20)}, lmax(mu_P) = {mpmath.nstr(lp, 20)}, diff = {mpmath.nstr(lq-lp, 6)}")
