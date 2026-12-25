"""Domino data for Propp's Problems 8-10 (Aztec diamonds and rectangles)."""
import sys
from pm import count

def graph(cells):
    cells = set(cells)
    nb = {v: [u for u in [(v[0]+1, v[1]), (v[0]-1, v[1]), (v[0], v[1]+1), (v[0], v[1]-1)] if u in cells] for v in cells}
    return sorted(cells, key=lambda p: (p[0] + p[1], p[0])), nb   # diagonal order keeps the frontier small

def factor(n):
    f, p = {}, 2
    while n > 1 and p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return '*'.join(f'{p}^{e}' if e > 1 else str(p) for p, e in sorted(f.items())) or '1'

def rect(r1, r2):
    """Cells (i,j) with |i+j| <= r1 and |i-j| <= r2 (r1, r2 of opposite parity), as in the repo's Problem 9."""
    R = r1 + r2
    return [(i, j) for i in range(-R, R+1) for j in range(-R, R+1) if abs(i+j) <= r1 and abs(i-j) <= r2]

def show(cells, dead=()):
    xs = [c[0] for c in cells]; ys = [c[1] for c in cells]
    for y in range(max(ys), min(ys)-1, -1):
        print(''.join('X' if (x, y) in cells and (x, y) not in dead else ('o' if (x, y) in dead else ' ') for x in range(min(xs), max(xs)+1)))
