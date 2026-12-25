"""Exact perfect-matching counts for lattice regions (lozenge and domino tilings).

count(cells, adj) counts perfect matchings of the graph on `cells` by a
frontier dynamic programme: cells are processed in a fixed order, and the state
is the set of later cells already claimed by an earlier cell.  Exact integers.
Standard-library Python 3.
"""
from fractions import Fraction


def count(order, nbrs):
    pos = {v: i for i, v in enumerate(order)}
    states = {frozenset(): 1}
    for v in order:
        new = {}
        for st, w in states.items():
            if v in st:
                s2 = st - {v}
                new[s2] = new.get(s2, 0) + w
                continue
            for u in nbrs[v]:
                if pos[u] > pos[v] and u not in st:
                    s2 = st | {u}
                    new[s2] = new.get(s2, 0) + w
        states = new
    return states.get(frozenset(), 0)


def ascii_region(rows):
    """Propp's vaxmaple pictures: 'A' = upward triangle, 'V' = downward.
    Horizontal neighbours share an edge; A at (r,c) shares its base with V at (r+1,c).
    'X' cells (dominoes) are joined to their four orthogonal neighbours."""
    cells = {(r, c): ch for r, row in enumerate(rows) for c, ch in enumerate(row) if ch in 'AVX'}
    nbrs = {v: [] for v in cells}
    for (r, c), ch in cells.items():
        for d in [(0, 1), (0, -1)]:
            u = (r + d[0], c + d[1])
            if u in cells:
                nbrs[(r, c)].append(u)
        if ch == 'A' and cells.get((r + 1, c)) == 'V':
            nbrs[(r, c)].append((r + 1, c)); nbrs[(r + 1, c)].append((r, c))
        if ch == 'X':
            for u in [(r + 1, c), (r - 1, c)]:
                if cells.get(u) == 'X':
                    nbrs[(r, c)].append(u)
    order = sorted(cells, key=lambda p: (p[1], p[0]))
    return order, nbrs


def hexagon(sides):
    """ASCII picture (rows of A/V) of the lattice hexagon with consecutive sides
    s1..s6, s1 = top side, listed clockwise (s2 = upper right, s6 = upper left)."""
    s1, s2, s3, s4, s5, s6 = sides
    assert s1 + s2 == s4 + s5 and s2 + s3 == s5 + s6
    rows, T, L = [], 2 * (s6 + s5 + 2), s1   # T = 2 * x-start of the top line of the row
    for r in range(s6 + s5):
        gl, gr = r < s6, r < s2               # left / right boundary slants outward
        B = L + (gl + gr - 1)
        ch = 'A' if gl else 'V'
        seq = ''
        for _ in range(L + B):
            seq += ch; ch = 'V' if ch == 'A' else 'A'
        col = T if gl else T + 1
        rows.append(' ' * col + seq)
        T = T - 1 if gl else T + 1
        L = B
    return rows


def macmahon(a, b, c):
    from math import prod
    num = prod(i + j + k - 1 for i in range(1, a + 1) for j in range(1, b + 1) for k in range(1, c + 1))
    den = prod(i + j + k - 2 for i in range(1, a + 1) for j in range(1, b + 1) for k in range(1, c + 1))
    return num // den


# ---------- geometry helpers for lozenge regions ----------
S3 = 3 ** 0.5 / 2


def centroid(cell, ch):
    r, c = cell
    return (c / 2, -(r + (2 / 3 if ch == 'A' else 1 / 3)) * S3)


def lozenge_graph(rows):
    cells = {(r, c): ch for r, row in enumerate(rows) for c, ch in enumerate(row) if ch in 'AV'}
    cen = {v: centroid(v, ch) for v, ch in cells.items()}
    mx = sum(p[0] for p in cen.values()) / len(cen)
    my = sum(p[1] for p in cen.values()) / len(cen)
    return cells, cen, (mx, my)


def near(cen, pt, eps=1e-6):
    return [v for v, p in cen.items() if abs(p[0] - pt[0]) < eps and abs(p[1] - pt[1]) < eps]


def remove(rows, dead):
    out = [list(r) for r in rows]
    for (r, c) in dead:
        out[r][c] = ' '
    return [''.join(r) for r in out]


def rot120(p, ctr):
    import math
    a = 2 * math.pi / 3
    x, y = p[0] - ctr[0], p[1] - ctr[1]
    return (ctr[0] + x * math.cos(a) - y * math.sin(a), ctr[1] + x * math.sin(a) + y * math.cos(a))
