"""Reproduce the data behind Propp's Problems 1-4 (lozenge tilings), 1998 list."""
from fractions import Fraction
import math, sys
from pm import *

def tilings(rows):
    return count(*ascii_region(rows))

def factor(n):
    f, p = {}, 2
    while n > 1 and p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return '*'.join(f'{p}^{e}' if e > 1 else str(p) for p, e in sorted(f.items())) or '1'

N = int(sys.argv[1]) if len(sys.argv) > 1 else 4

print('Problem 1: hexagon 2n-1,2n,2n-1; fraction of tilings containing the central lozenge')
for n in range(1, N + 1):
    rows = hexagon((2*n-1, 2*n, 2*n-1, 2*n-1, 2*n, 2*n-1))
    cells, cen, ctr = lozenge_graph(rows)
    nb = ascii_region(rows)[1]
    # central lozenge: adjacent A,V pair whose centroid midpoint is the centre
    pair = [(u, v) for u in cells for v in cells if cells[u] == 'A' and v in nb[u]
            and abs((cen[u][0]+cen[v][0])/2-ctr[0]) < 1e-6 and abs((cen[u][1]+cen[v][1])/2-ctr[1]) < 1e-6]
    assert len(pair) == 1
    tot, cnt = tilings(rows), tilings(remove(rows, pair[0]))
    print(f'  n={n}: {cnt}/{tot} = {Fraction(cnt, tot)}')

print('Problem 2: hexagon n,n+1,n,n+1,n,n+1 minus the central unit triangle')
for n in range(1, N + 2):
    rows = hexagon((n, n+1, n, n+1, n, n+1))
    cells, cen, ctr = lozenge_graph(rows)
    c = near(cen, ctr)
    assert len(c) == 1, c
    t = tilings(remove(rows, c))
    print(f'  n={n}: {t} = {factor(t)}')

print('Problem 3: hexagon 2n,2n+3,... minus the middle unit triangle on each long side')
for n in range(0, N):
    s = (2*n+3, 2*n, 2*n+3, 2*n, 2*n+3, 2*n)   # long sides s1, s3, s5
    rows = hexagon(s)
    cells, cen, ctr = lozenge_graph(rows)
    top = sorted([v for v in cells if v[0] == 0 and cells[v] == 'V'], key=lambda v: v[1])
    assert len(top) == 2*n+3
    m = top[n+1]
    dead = [m] + near(cen, rot120(cen[m], ctr), 1e-4) + near(cen, rot120(rot120(cen[m], ctr), ctr), 1e-4)
    assert len(dead) == 3
    t = tilings(remove(rows, dead))
    print(f'  n={n}: {t} = {factor(t)}')

print('Problem 4: regular hexagon n minus an up and a down triangle at the centre')
for n in range(1, N + 2):
    rows = hexagon((n,) * 6)
    cells, cen, ctr = lozenge_graph(rows)
    six = [v for v in cells if abs(math.dist(cen[v], ctr) - 1/math.sqrt(3)) < 1e-6]
    assert len(six) == 6
    ang = {v: math.atan2(cen[v][1]-ctr[1], cen[v][0]-ctr[0]) for v in six}
    ups = [v for v in six if cells[v] == 'A']; u = ups[0]
    tot = macmahon(n, n, n)
    for v in [w for w in six if cells[w] == 'V']:
        d = abs((ang[u]-ang[v]+math.pi) % (2*math.pi) - math.pi)
        kind = 'adjacent' if d < 1.1 else 'opposite' if d > 3.0 else None
        if kind is None: continue
        t = tilings(remove(rows, [u, v]))
        extra = f'; P - 1/3 = {Fraction(t, tot) - Fraction(1, 3)}' if kind == 'adjacent' else ''
        print(f'  n={n} {kind}: {t} = {factor(t)}{extra}')
