"""Compute dim grt_1(K)_n for small weights n directly from the defining
equations (antisymmetry, hexagon, cabling, pentagon in U(t_4)), over F_2 and
over F_p for a large prime p (whose rank equals the rational rank with
overwhelming probability, and is in any case >= dim over Q by semicontinuity
in the other direction: dim_Q <= dim_{F_p}).

Model of U(t_4): t_4 = F(t14,t24,t34) x| t_3, t_3 = F(t12,t23) + K c with
c = t12+t13+t23 central in t_3.  Normal form: (F3-word, t3-word, power of c).
Only integer arithmetic; ranks are taken mod 2 and mod P.

Compares with d_n = dim of the weight-n part of Lie(s3,s5,s7,...).
Usage: python3 grt_dims.py NMAX  |  python3 grt_dims.py NMIN NMAX [nopent]
"""
import sys, itertools
from functools import lru_cache
from collections import defaultdict

A, B, D = 'a', 'b', 'd'      # t14, t24, t34
U, V, C = 'u', 'v', 'c'      # t12, t23, c

def comm(x, y):  # [x,y] of single letters as dict of F3 words
    r = defaultdict(int); r[(x, y)] += 1; r[(y, x)] -= 1; return r

def add(r, s, k=1):
    for w, c in s.items():
        r[w] += k * c
    return r

# derivation action of t3 letters on F3 generators
def gen_action(g, e):
    r = defaultdict(int)
    if g == U:
        if e == A: add(r, comm(A, B))
        elif e == B: add(r, comm(B, A))
    elif g == V:
        if e == B: add(r, comm(B, D))
        elif e == D: add(r, comm(D, B))
    elif g == C:   # D_c(x) = -[a+b+d, x]
        for z in (A, B, D):
            if z != e:
                add(r, comm(z, e), -1)
    return r

@lru_cache(maxsize=None)
def deriv(g, w):
    """D_g applied to the F3 word w (tuple), as tuple of (word, coef)."""
    r = defaultdict(int)
    for i, e in enumerate(w):
        for m, c in gen_action(g, e).items():
            r[w[:i] + m + w[i + 1:]] += c
    return tuple((k, c) for k, c in r.items() if c)

@lru_cache(maxsize=None)
def push(L, w):
    """L * w with L a word in t3 letters, w an F3 word, rewritten as
    sum of  w' * L'  (L' a subsequence of L).  Returns tuple of ((w', L'), coef)."""
    if not L:
        return (((w, ()), 1),)
    Lp, g = L[:-1], L[-1]
    r = defaultdict(int)
    # g w = D_g(w) + w g
    for w2, c2 in deriv(g, w):
        for (w3, L3), c3 in push(Lp, w2):
            r[(w3, L3)] += c2 * c3
    for (w3, L3), c3 in push(Lp, w):
        r[(w3, L3 + (g,))] += c3
    return tuple((k, c) for k, c in r.items() if c)

def norm_t3(L):
    """move c's to the end (c central in t3)."""
    j = L.count(C)
    return tuple(x for x in L if x != C), j

def mul_gen(X, g):
    """X (dict over (w, s, j)) times a single generator letter g."""
    r = defaultdict(int)
    if g in (U, V):
        for (w, s, j), c in X.items():
            r[(w, s + (g,), j)] += c
    elif g == C:
        for (w, s, j), c in X.items():
            r[(w, s, j + 1)] += c
    else:
        for (w, s, j), c in X.items():
            L = s + (C,) * j
            for (w2, L2), c2 in push(L, (g,)):
                s2, j2 = norm_t3(L2)
                r[(w + w2, s2, j2)] += c * c2
    return {k: v for k, v in r.items() if v}

def mul_lin(X, lin, P):
    """X times a linear combination of generators: lin = [(letter, coef)]."""
    r = defaultdict(int)
    for g, k in lin:
        for key, c in mul_gen(X, g).items():
            r[key] = (r[key] + k * c) % P
    return {k: v for k, v in r.items() if v}

T = {'t12': [(U, 1)], 't23': [(V, 1)], 't13': [(C, 1), (U, -1), (V, -1)],
     't14': [(A, 1)], 't24': [(B, 1)], 't34': [(D, 1)]}
def S(*names):
    r = defaultdict(int)
    for nm in names:
        for g, k in T[nm]:
            r[g] += k
    return [(g, k) for g, k in r.items() if k]

PENT = [  # (sign, X, Y):  psi(12,23+24)+psi(13+23,34) - psi(23,34) - psi(12+13,24+34) - psi(12,23)
    (1, S('t12'), S('t23', 't24')),
    (1, S('t13', 't23'), S('t34')),
    (-1, S('t23'), S('t34')),
    (-1, S('t12', 't13'), S('t24', 't34')),
    (-1, S('t12'), S('t23')),
]

def lyndon(n):
    out = []
    for w in itertools.product('xy', repeat=n):
        if all(w < w[i:] + w[:i] for i in range(1, n)):
            out.append(w)
    return out

def std_bracket(w):
    """standard bracketing of a Lyndon word -> dict over x,y words."""
    if len(w) == 1:
        return {w: 1}
    # split at longest proper Lyndon suffix
    for i in range(1, len(w)):
        v = w[i:]
        if all(v < v[k:] + v[:k] for k in range(1, len(v))) or len(v) == 1:
            if all(w[:i] < w[:i][k:] + w[:i][:k] for k in range(1, i)) or i == 1:
                L, R = std_bracket(w[:i]), std_bracket(v)
                r = defaultdict(int)
                for a, ca in L.items():
                    for b, cb in R.items():
                        r[a + b] += ca * cb; r[b + a] -= ca * cb
                return {k: c for k, c in r.items() if c}
    raise ValueError

def free_eval(word, sub):
    """evaluate word in x,y under linear substitution sub[x]=[(letter,coef)] in K<x,y>."""
    r = {(): 1}
    for ch in word:
        nr = defaultdict(int)
        for w, c in r.items():
            for g, k in sub[ch]:
                nr[w + (g,)] += c * k
        r = nr
    return r

def rank_mod(rows, ncols, p):
    rows = [[x % p for x in r] for r in rows]
    rank, col = 0, 0
    piv_rows = []
    M = [r for r in rows if any(r)]
    for col in range(ncols):
        pr = next((i for i in range(rank, len(M)) if M[i][col] % p), None)
        if pr is None:
            continue
        M[rank], M[pr] = M[pr], M[rank]
        inv = pow(M[rank][col], p - 2, p) if p > 2 else 1
        M[rank] = [(x * inv) % p for x in M[rank]]
        for i in range(len(M)):
            if i != rank and M[i][col]:
                f = M[i][col]
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[rank])]
        rank += 1
    return rank

def d_n(n):
    # dims of free Lie algebra on generators of weights 3,5,7,...: via Witt-type formula
    # computed from the Hilbert series of its universal enveloping algebra 1/(1 - sum t^{2k+1}).
    from sympy import mobius, divisors
    N = n
    a = [0] * (N + 1)  # coefficients of 1/(1-g(t)), g = t^3+t^5+...
    a[0] = 1
    for m in range(1, N + 1):
        a[m] = sum(a[m - k] for k in range(3, m + 1, 2))
    # log(1/(1-g)) = sum_m (sum_{d|m} d * dim_d / m ) ... use: dim_n = (1/n) sum_{d|n} mu(n/d) c_d,
    # where c_d are coefficients of t d/dt log(1/(1-g)).
    import math
    # c_m = m * [t^m] log(1/(1-g)) = sum over compositions; compute via recursion c_m = m g_m + sum_{k<m} g_k c_{m-k} ... simpler:
    g = [0] * (N + 1)
    for k in range(3, N + 1, 2):
        g[k] = 1
    c = [0] * (N + 1)
    for m in range(1, N + 1):
        c[m] = m * g[m] + sum(g[k] * c[m - k] for k in range(1, m))
    return sum(mobius(n // d) * c[d] for d in divisors(n)) // n

def main(nmin, nmax, use_pent=True):
    BIG = 2147483629
    for n in range(nmin, nmax + 1):
        basis = [std_bracket(w) for w in lyndon(n)]
        # pentagon values for every word
        words = list(itertools.product('xy', repeat=n))
        pent = {}
        for P in (2, BIG):
            pv = {}
            for sign, X, Y in (PENT if use_pent else []):
                sub = {'x': X, 'y': Y}
                cache = {(): {((), (), 0): 1}}
                for w in words:
                    for i in range(1, n + 1):
                        pre = tuple(w[:i])
                        if pre not in cache:
                            cache[pre] = mul_lin(cache[pre[:-1]], sub[pre[-1]], P)
                    for key, c in cache[tuple(w)].items():
                        pv.setdefault(tuple(w), defaultdict(int))
                        pv[tuple(w)][key] = (pv[tuple(w)][key] + sign * c) % P
            pent[P] = pv
        # assemble equations
        res = {}
        for P in (2, BIG):
            cols = []
            for b in basis:
                eq = defaultdict(int)
                for w, cw in b.items():
                    for key, c in pent[P].get(w, {}).items():
                        eq[('P',) + key] += cw * c
                    # antisymmetry psi(x,y)+psi(y,x)
                    for key, c in free_eval(w, {'x': [('x', 1)], 'y': [('y', 1)]}).items():
                        eq[('A', key)] += cw * c
                    for key, c in free_eval(w, {'x': [('y', 1)], 'y': [('x', 1)]}).items():
                        eq[('A', key)] += cw * c
                    # hexagon psi(x,y)+psi(y,-x-y)+psi(-x-y,x)
                    for sub in ({'x': [('x', 1)], 'y': [('y', 1)]},
                                {'x': [('y', 1)], 'y': [('x', -1), ('y', -1)]},
                                {'x': [('x', -1), ('y', -1)], 'y': [('x', 1)]}):
                        for key, c in free_eval(w, sub).items():
                            eq[('H', key)] += cw * c
                    # cabling [x, psi(x,y)] - [x+y, psi(-x-y, y)]
                    for key, c in free_eval(w, {'x': [('x', 1)], 'y': [('y', 1)]}).items():
                        eq[('C', ('x',) + key)] += cw * c; eq[('C', key + ('x',))] -= cw * c
                    for key, c in free_eval(w, {'x': [('x', -1), ('y', -1)], 'y': [('y', 1)]}).items():
                        for z in 'xy':
                            eq[('C', (z,) + key)] -= cw * c; eq[('C', key + (z,))] += cw * c
                cols.append(eq)
            keys = sorted(set().union(*[set(e) for e in cols]), key=repr)
            rows = [[cols[j].get(k, 0) for j in range(len(basis))] for k in keys]
            res[P] = len(basis) - rank_mod(rows, len(basis), P)
        print(f"{'' if use_pent else '[no pentagon] '}n={n}: dim Lie_n={len(basis)}  dim grt1(F_2)_n={res[2]}  dim grt1(F_p)_n={res[BIG]} (p={BIG})  d_n={d_n(n)}", flush=True)

if __name__ == '__main__':
    a = sys.argv[1:]
    nmin, nmax = (int(a[0]), int(a[1])) if len(a) >= 2 else (1, int(a[0]) if a else 7)
    main(nmin, nmax, use_pent=not (len(a) > 2 and a[2] == 'nopent'))
