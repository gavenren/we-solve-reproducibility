"""Check Chapman's degree-2 counterexamples to the Gotsman-Linial conjecture.

B. Chapman, "The Gotsman-Linial Conjecture is False", SODA 2018, arXiv:2108.02288.
For odd n >= 5 he takes q(x, y) = 3y^2 - x^2 + 2xy + y - x - 3 with
x = x1 + x2 and y = x3 + ... + xn, and f = sgn q(x, y).  The conjectured
maximiser f* = sgn p*(x1 + ... + xn), where p* is monic of degree d with roots
at the d integers closest to 0 of parity opposite to n.

D[f] = number of hypercube edges {u, v} with f(u) != f(v); AS[f] = 2^(1-n) D[f].
Everything is brute force over {-1, 1}^n.
"""
from itertools import product


def dichromatic(f, n):
    pts = list(product((-1, 1), repeat=n))
    val = {p: f(p) for p in pts}
    d = 0
    for p in pts:
        for i in range(n):
            if p[i] == -1:
                q = p[:i] + (1,) + p[i + 1:]
                d += val[p] != val[q]
    return d


def fstar(n, d):
    par = (n + 1) % 2  # roots have parity opposite to n
    cands = sorted((r for r in range(-n - 2, n + 3) if r % 2 == par), key=lambda r: (abs(r), r))
    roots = cands[:d]

    def f(p):
        s = sum(p)
        v = 1
        for r in roots:
            v *= s - r
        assert v != 0
        return v > 0
    return f, roots


def chapman(n):
    def f(p):
        x = p[0] + p[1]
        y = sum(p[2:])
        v = 3 * y * y - x * x + 2 * x * y + y - x - 3
        assert v != 0, "q vanishes on the cube"
        return v > 0
    return f


for n in range(5, 16, 2):
    fs, roots = fstar(n, 2)
    ds = dichromatic(fs, n)
    dc = dichromatic(chapman(n), n)
    print(f"n={n:2d}  roots of p*={roots}  D[f*]={ds}  D[Chapman]={dc}  "
          f"excess={dc - ds}  ratio={dc / ds:.6f}")
