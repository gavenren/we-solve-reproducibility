"""Lemma 2 of Abdul-Hadi (Zenodo 25333241): Q = Mat2(F4) x| SL2(F4) is not 2-generated.
Checks the cocycle identity d*(hj) = d*(h) + h d*(j) and that no nonzero (w,u,lam) in F4^5
satisfies A w = u + h u + lam d*(h) for all (A,h) in Q; with the paper's dimension count
(4 equations, 5 unknowns for any two elements) this proves the lemma. Also exp Q = 60."""
import itertools, sys
sys.argv = ['x']; exec(open('check_prop5.py').read().split('# orbits of S')[0])
def vec_mul(h, v):
    a, b, c, d = unpack(h); return (MUL[a][v[0]] ^ MUL[b][v[1]], MUL[c][v[0]] ^ MUL[d][v[1]])
def sq(x): return MUL[x][x]
def dstar(h):
    a, b, c, d = unpack(h); return (sq(MUL[a][b]), sq(MUL[c][d]))
add = lambda u, v: (u[0] ^ v[0], u[1] ^ v[1])
smul = lambda l, v: (MUL[l][v[0]], MUL[l][v[1]])
print("cocycle identity on all 3600 pairs:", all(dstar(MM[h, j]) == add(dstar(h), vec_mul(h, dstar(j))) for h in S for j in S))
def holds(A, h, w, u, l):
    return vec_mul(A, w) == add(add(u, vec_mul(h, u)), smul(l, dstar(h)))
gens = [(A, I) for A in range(256)] + [(0, h) for h in S]   # these generate Q
sols = [x for x in itertools.product(range(4), repeat=5) if any(x)
        and all(holds(A, h, x[0:2], x[2:4], x[4]) for A, h in gens)]
print("nonzero (w,u,lam) valid on all of Q:", len(sols))
# exponent of Q: (A,h)^n
from math import lcm
def order(A, h):
    n, B, k = 1, A, h
    while not (B == 0 and k == I):
        B, k = B ^ MM[k, A], MM[k, h]; n += 1
    return n
print("exp Q =", lcm(*{order(A, h) for A in range(256) for h in S}))
