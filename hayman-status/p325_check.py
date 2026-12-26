"""Hayman Problem 3.25: is there a nonzero polynomial R(x,y,z) with Laplacian((x^4+y^4+z^4) R) = 0?
Exact linear algebra over Q: for each degree bound d, the map R -> Laplacian(Q R) on polynomials of
degree <= d is injective (kernel 0). This is consistent with Brelot-Choquet (a divisor of a harmonic
polynomial must change sign; Q >= 0 vanishes only at the origin)."""
import sympy as sp, itertools, sys
x, y, z = sp.symbols('x y z'); Q = x**4 + y**4 + z**4
D = int(sys.argv[1]) if len(sys.argv) > 1 else 8
for d in range(0, D + 1):
    mons = [x**a * y**b * z**c for a, b, c in itertools.product(range(d + 1), repeat=3) if a + b + c <= d]
    imgs = [sp.Poly(sp.diff(Q*m, x, 2) + sp.diff(Q*m, y, 2) + sp.diff(Q*m, z, 2), x, y, z) for m in mons]
    keys = sorted({k for p in imgs for k in p.as_dict()})
    M = sp.Matrix([[p.as_dict().get(k, 0) for p in imgs] for k in keys])
    r = M.rank()
    print(f'deg R <= {d}: {len(mons)} unknowns, rank {r}, kernel dim {len(mons) - r}', flush=True)
    assert r == len(mons)
