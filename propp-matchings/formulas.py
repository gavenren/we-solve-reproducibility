"""Compare exact counts with the published closed forms (Problems 2, 3, 4-opposite)."""
from fractions import Fraction
from math import comb, factorial, prod, dist, sqrt, atan2, pi
from pm import *

def tilings(rows): return count(*ascii_region(rows))
cl = lambda x: -(-x // 2); fl = lambda x: x // 2
B = lambda a, b, c: macmahon(a, b, c) if min(a, b, c) > 0 else 1

print('Problem 2 vs Okada-Krattenthaler Thm 1 (a=b=c=n):')
for n in range(1, 8):
    rows = hexagon((n, n+1, n, n+1, n, n+1)); cells, cen, ctr = lozenge_graph(rows)
    t = tilings(remove(rows, near(cen, ctr)))
    f = B(cl(n), cl(n), cl(n)) * B(cl(n+1), fl(n), cl(n)) * B(cl(n), cl(n+1), fl(n)) * B(fl(n), cl(n), cl(n+1))
    print(f'  n={n}: {t == f}')

print('Problem 3 vs Eisenkolbl Cor. 2 (math/9712261):')
def eis(n):
    poch = prod(range(n+2, 3*n+2))
    sf = lambda m: prod(factorial(k) for k in range(m+1))
    return Fraction(poch**6 * sf(2*n)**3 * sf(6*n+2), sf(4*n+2)**3) * (n+1)**3 * (3*n+1) * (3*n+2)**2
for n in range(0, 4):
    rows = hexagon((2*n+3, 2*n, 2*n+3, 2*n, 2*n+3, 2*n)); cells, cen, ctr = lozenge_graph(rows)
    top = sorted([v for v in cells if v[0] == 0 and cells[v] == 'V'], key=lambda v: v[1]); m = top[n+1]
    dead = [m] + near(cen, rot120(cen[m], ctr), 1e-4) + near(cen, rot120(rot120(cen[m], ctr), ctr), 1e-4)
    t = tilings(remove(rows, dead))
    print(f'  n={n}: count={t} formula={eis(n)} equal={t == eis(n)}')

print('Problem 4 (opposite case) vs Eisenkolbl Thms 1-2 (math/9810019), sides n,n,N=n:')
def fliege(n, N, s):
    if N % 2 == 0:
        m = N // 2
        return Fraction((2*m-1) * comb(2*m-2, m-1) * comb(2*n-2*s, n-s) * comb(2*s, s), comb(2*m+2*n, m+n)) * macmahon(n, n, 2*m)
    m = (N - 1) // 2
    return Fraction((2*m+1) * comb(2*m, m) * comb(2*n-2*s, n-s) * comb(2*s-2, s-1), comb(2*m+2*n, m+n)) * macmahon(n, n, 2*m+1)
for n in range(1, 7):
    rows = hexagon((n,) * 6); cells, cen, ctr = lozenge_graph(rows)
    six = [v for v in cells if abs(dist(cen[v], ctr) - 1/sqrt(3)) < 1e-6]
    u = [v for v in six if cells[v] == 'A'][0]
    opp = [v for v in six if cells[v] == 'V' and dist(cen[u], cen[v]) > 1.1][0]
    t = tilings(remove(rows, [u, opp]))
    cands = [s for s in range(1, n+1) if fliege(n, n, s) == t]
    print(f'  n={n}: count={t}; theorem value equals count for vertex index s in {cands}')

print('Problem 10 vs Helfgott-Gessel, Section 6 (math/9810143), a=2k-1, b=2k, r_0=k-1:')
from aztec import rect, graph
from aztec import count as dcount
def V(n): return prod(factorial(i) for i in range(1, n+1))
def hg10(k):
    t = [x for x in range(0, 2*k) if x != k-1]          # {0,...,a} minus {r_0}
    ev = [t[2*i] for i in range(k)]; od = [t[2*i+1] for i in range(k-1)]
    p = prod(ev[j1]-ev[j0] for j1 in range(k) for j0 in range(j1)) * prod(od[j1]-od[j0] for j1 in range(k-1) for j0 in range(j1))
    return Fraction(2**(k*k+k-1) * p, V(k-2) * V(k-1))
for k in range(1, 6):
    c = set(rect(2*k-1, 2*k)); c.discard((1, 0))
    t = dcount(*graph(c))
    print(f'  n={k}: count={t} formula={hg10(k)} equal={t == hg10(k)}')
