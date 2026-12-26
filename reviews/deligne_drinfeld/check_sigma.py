"""(1) Willwacher's characteristic-2 generators (Theorem 1.3, formula (8)):
sigma3 = [x+y,[x,y]], sigma_{2m+3} = {[x,y], sigma_{2m+1}} (Ihara bracket)
satisfy all defining equations of grt_1(F_2), checked for sigma3, sigma5, sigma7.
(2) Willwacher Lemma 2.3 / Theorem 2.2 for sigma3,5,7: Phi(psi) = P(0,B,C) lies in
Lie(C,[B,C]) (checked by computing P = iota^{-1} psi by leading-word division)."""
import itertools
from collections import defaultdict
import grt_dims as G

def mul(p, q, P=2):
    r = defaultdict(int)
    for a, ca in p.items():
        for b, cb in q.items():
            r[a + b] = (r[a + b] + ca * cb) % P
    return {k: v for k, v in r.items() if v}
def addp(*ps, P=2):
    r = defaultdict(int)
    for p in ps:
        for k, v in p.items():
            r[k] = (r[k] + v) % P
    return {k: v for k, v in r.items() if v}
def br(p, q): return addp(mul(p, q), mul(q, p))  # char 2
X = {('x',): 1}; Y = {('y',): 1}
def Dpsi(psi, phi):
    """derivation D_psi(x)=0, D_psi(y)=[y,psi] applied to phi."""
    r = {}
    ypsi = br(Y, psi)
    for w, c in phi.items():
        for i, ch in enumerate(w):
            if ch == 'y':
                r = addp(r, mul(mul({w[:i]: c}, ypsi), {w[i + 1:]: 1}))
    return r
def ihara(psi, phi): return addp(br(psi, phi), Dpsi(psi, phi), Dpsi(phi, psi))

xy = br(X, Y)
sig = {3: br(addp(X, Y), xy)}
sig[5] = ihara(xy, sig[3]); sig[7] = ihara(xy, sig[5])

def equations_ok(psi, n, P=2, use_pent=True):
    words = list(itertools.product('xy', repeat=n))
    tot = defaultdict(int)
    if use_pent:
        for sign, Xs, Ys in G.PENT:
            sub = {'x': Xs, 'y': Ys}
            cache = {(): {((), (), 0): 1}}
            for w, cw in psi.items():
                for i in range(1, n + 1):
                    pre = w[:i]
                    if pre not in cache:
                        cache[pre] = G.mul_lin(cache[pre[:-1]], sub[pre[-1]], P)
                for key, c in cache[w].items():
                    tot[('P',) + key] = (tot[('P',) + key] + sign * cw * c) % P
    for w, cw in psi.items():
        for sub, tag in (({'x': [('x', 1)], 'y': [('y', 1)]}, 'A'), ({'x': [('y', 1)], 'y': [('x', 1)]}, 'A'),
                         ({'x': [('x', 1)], 'y': [('y', 1)]}, 'H'), ({'x': [('y', 1)], 'y': [('x', -1), ('y', -1)]}, 'H'),
                         ({'x': [('x', -1), ('y', -1)], 'y': [('x', 1)]}, 'H')):
            for key, c in G.free_eval(w, sub).items():
                tot[(tag, key)] = (tot[(tag, key)] + cw * c) % P
        for key, c in G.free_eval(w, {'x': [('x', 1)], 'y': [('y', 1)]}).items():
            tot[('C', ('x',) + key)] += cw * c; tot[('C', key + ('x',))] -= cw * c
        for key, c in G.free_eval(w, {'x': [('x', -1), ('y', -1)], 'y': [('y', 1)]}).items():
            for z in 'xy':
                tot[('C', (z,) + key)] -= cw * c; tot[('C', key + (z,))] += cw * c
    return all(v % P == 0 for v in tot.values())

for n in (3, 5, 7):
    assert sig[n] and equations_ok(sig[n], n), n
    print(f"sigma{n}: nonzero, {len(sig[n])} terms, satisfies antisymmetry, hexagon, cabling, pentagon over F_2")

# (3) iota^{-1}: A->xx, B->y, C->xy+yx ; divide by leading words (prefix code xx, xy, y)
def iota_inv(psi):
    psi = dict(psi); out = defaultdict(int)
    img = {'A': {('x', 'x'): 1}, 'B': {('y',): 1}, 'C': {('x', 'y'): 1, ('y', 'x'): 1}}
    while psi:
        w = max(psi)  # lex with x>y: compare via key
        w = max(psi, key=lambda t: tuple(0 if ch == 'y' else 1 for ch in t))
        # factor w into xx, xy, y
        word, i = [], 0
        while i < len(w):
            if w[i] == 'y': word.append('B'); i += 1
            elif i + 1 < len(w) and w[i + 1] == 'x': word.append('A'); i += 2
            elif i + 1 < len(w): word.append('C'); i += 2
            else: raise ValueError('not in image')
        out[tuple(word)] = (out[tuple(word)] + 1) % 2
        p = {(): 1}
        for L in word:
            p = mul(p, img[L])
        psi = addp(psi, p)
    return {k: v for k, v in out.items() if v}

def in_span_lie_C_BC(f, n):
    """check f (assoc poly in B,C) lies in Lie(C,[B,C]) of weight n: span of
    bracket monomials in C (wt 2) and g1=[B,C] (wt 3), computed by brute force."""
    gens = {'C': ({('C',): 1}, 2), 'g': ({('B', 'C'): 1, ('C', 'B'): 1}, 3)}
    # all Lie monomials up to weight n by iterated brackets of generators
    level = {2: [gens['C'][0]], 3: [gens['g'][0]]}
    elems = defaultdict(list); elems[2].append(gens['C'][0]); elems[3].append(gens['g'][0])
    for w in range(4, n + 1):
        for a in range(2, w - 1):
            for p in elems[a]:
                for q in elems[w - a]:
                    b = br(p, q)
                    if b: elems[w].append(b)
    span = elems[n]
    keys = sorted(set().union(*[set(s) for s in span], set(f)))
    M = [[s.get(k, 0) for s in span] for k in keys]
    Mf = [row + [f.get(k, 0)] for row, k in zip(M, keys)]
    return G.rank_mod(M, len(span), 2) == G.rank_mod(Mf, len(span) + 1, 2)

for n in (3, 5, 7):
    Pp = iota_inv(sig[n])
    f = {tuple(ch for ch in w): c for w, c in Pp.items() if 'A' not in w}
    assert f and in_span_lie_C_BC(f, n)
    print(f"sigma{n}: Phi(sigma{n}) = P(0,B,C) is nonzero and lies in Lie(C,[B,C])")
