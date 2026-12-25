"""Exact check of Fischer's moments-of-inertia formulas (Propp, Problem 7).

Lozenge tilings of the a,b,c hexagon <-> plane partitions pi in an a x b box with entries <= c.
Cube [i-1,i]x[j-1,j]x[h-1,h] in 3D; project (X,Y,Z) -> (x,y) = ((X-Y)*sqrt3/2, Z-(X+Y)/2).
Horizontal lozenges = top faces: for each cell (i,j) the face at height pi_ij, centre (i-1/2, j-1/2, pi_ij).
We compute, exactly (rationals), E sum (x-xbar)^2 and E sum (y-ybar)^2 over the ab horizontal lozenges
for a uniformly random tiling, with (xbar,ybar) the hexagon centre, using a row-transfer DP.
"""
from fractions import Fraction as Fr
from itertools import combinations_with_replacement
from math import comb
import sys

def rows(b, c):
    # non-increasing sequences of length b, entries 0..c
    return [tuple(sorted(t, reverse=True)) for t in combinations_with_replacement(range(c + 1), b)]

def moments(a, b, c):
    R = rows(b, c)
    idx = {r: k for k, r in enumerate(R)}
    succ = [[k2 for k2, r2 in enumerate(R) if all(x >= y for x, y in zip(r, r2))] for r in R]
    # forward counts f[t][k]: number of ways for rows 1..t with row t = R[k]
    f = [[1] * len(R)]
    for t in range(1, a):
        g = [0] * len(R)
        for k, s in enumerate(succ):
            for k2 in s: g[k2] += f[-1][k]
        f.append(g)
    # backward counts bk[t][k]: completions of rows t+1..a given row t = R[k]
    bk = [None] * a
    bk[a - 1] = [1] * len(R)
    for t in range(a - 2, -1, -1):
        bk[t] = [sum(bk[t + 1][k2] for k2 in succ[k]) for k in range(len(R))]
    Z = sum(f[a - 1])
    assert Z == mac(a, b, c), (Z, mac(a, b, c))
    # centre: y-coordinate of hexagon centre. Hexagon vertices of the projected box: compute mean of the 6 corners.
    corners = [(0,0,0),(a,0,0),(a,b,0),(0,b,0),(0,0,c),(a,0,c),(a,b,c),(0,b,c)]
    proj = lambda X, Y, Z_: (Fr(X - Y), Fr(Z_) - Fr(X + Y, 2))   # x stored in units of sqrt3/2
    # centre = projection of box centre
    xc, yc = proj(Fr(a, 2), Fr(b, 2), Fr(c, 2))
    H = Fr(0); V = Fr(0)
    for t in range(a):
        i = t + 1
        for k, r in enumerate(R):
            w = f[t][k] * bk[t][k]
            if not w: continue
            p = Fr(w, Z)
            for jj, h in enumerate(r):
                j = jj + 1
                x, y = proj(Fr(2 * i - 1, 2), Fr(2 * j - 1, 2), h)
                H += p * (x - xc) ** 2
                V += p * (y - yc) ** 2
    return H, V   # H in units of (sqrt3/2)^2, V in Euclidean units (lozenge side 1)

def mac(a, b, c):
    from math import prod
    num = prod(i + j + k - 1 for i in range(1, a + 1) for j in range(1, b + 1) for k in range(1, c + 1))
    den = prod(i + j + k - 2 for i in range(1, a + 1) for j in range(1, b + 1) for k in range(1, c + 1))
    return num // den

def fischer(a, b, c):
    return Fr(a * b * (a * a + b * b - 2), 12), Fr(a * b * (a * a + b * b - 2 + 4 * c * c + 4 * a * c + 4 * b * c), 12)

if __name__ == '__main__':
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    bad = 0; ratios = set(); n = 0
    for a in range(1, N + 1):
        for b in range(1, N + 1):
            for c in range(1, N + 1):
                H, V = moments(a, b, c)
                FH, FV = fischer(a, b, c)
                ok = (H == FH) and (FV == 4 * V)
                n += 1; bad += not ok
                if not ok: print('MISMATCH', a, b, c, H, FH, V, FV)
    print(f'checked {n} triples a,b,c <= {N}: {bad} mismatches')
    print('a=b=c=n, vertical moment (Fischer units = 4 x Euclidean):', [4 * moments(m, m, m)[1] for m in range(1, N + 1)])
    print('7n^4/6 - n^2/6:', [Fr(7 * m**4 - m * m, 6) for m in range(1, N + 1)])
