"""Checks of the finite construction in Iosevich–Yavicoli, "The geometric case of the Erdős similarity
conjecture. A human exposition of the OpenAI proof" (arXiv:2611.02454v1), in exact rational arithmetic,
on small trees (the parameters of the actual proof are astronomically large; the lemmas below are
statements about any parameters).

 4.1  index intervals: the worked example (r1=2, s1=5, r2=6, s2=25) and the span bound b*_e - a_e + 1 <= 2 r_h
 4.2  stable base points keep every earlier cell label; density of unstable points <= 4 kappa c q^(g+1)
 4.3  x and x + t q^n (n in W_e) have distinct labels in the grid b_e
 5.2  for a stable x whose route has a first default vertex U, a successful local test implies membership in B
 6.1  P(all local tests fail | xi) = (1 - p/2)^((M-1) r), estimated by simulation with lazily sampled tables
 7.3  the local tests are constant between consecutive crossing times; #representatives <= D_{M,q}(r)
Tables are sampled lazily (an entry is drawn the first time it is read), which realises the same
finite product probability space.
"""
import random, math
from fractions import Fraction as Fr
rnd = random.Random(11)

class Tree:
    def __init__(s, q, M, d, g, r0):
        s.q, s.M, s.d, s.g = q, M, d, g
        r = {1: r0}; sig = {1: M*r0 + (M-1)*g}
        for h in range(2, d+1):
            r[h] = max(r0, g + sig[h-1]); sig[h] = M*(r[h] + g + sig[h-1]) + (M-1)*g
        s.r, s.sig = r, sig
        n0 = 1
        while 2*q**n0 > Fr(1, 4): n0 += 1
        s.edges = []                       # preorder list of addresses
        def pre(addr):
            if len(addr) == d: return
            for i in range(1, M+1):
                s.edges.append(addr + (i,)); pre(addr + (i,))
        pre(())
        s.W = {}; nxt = n0
        for e in s.edges:
            h = d - (len(e) - 1)           # height of the vertex the edge leaves
            s.W[e] = (nxt, nxt + r[h] - 1); nxt += r[h] + g
        s.kappa = len(s.edges)
        s.c = 4/(1-q)
        s.N = {}
    def Nb(s, b):
        if b not in s.N:
            t = s.c * (1/s.q)**b; k = 0
            while 2**k < t: k += 1
            s.N[b] = 2**k
        return s.N[b]
    def J(s, b, z):
        fz = z - math.floor(z); return math.floor(s.Nb(b)*fz)
    def bstar(s, e):
        return max(s.W[f][1] for f in s.edges if f[:len(e)] == e)

# ---- 4.1 worked example and span bound
T = Tree(Fr(1, 2), 2, 2, 1, 2)
assert T.r == {1: 2, 2: 6} and T.sig == {1: 5, 2: 25}
for (q, M, d, g, r0) in [(Fr(1, 2), 2, 2, 1, 2), (Fr(1, 2), 3, 3, 2, 1), (Fr(2, 3), 3, 2, 3, 2), (Fr(9, 10), 2, 4, 1, 3)]:
    T = Tree(q, M, d, g, r0)
    for e in T.edges:
        h = T.d - (len(e)-1); a, b = T.W[e]
        assert T.bstar(e) - a + 1 <= 2*T.r[h]
    # intervals in preorder with exactly g gaps
    for e, f in zip(T.edges, T.edges[1:]): assert T.W[f][0] == T.W[e][1] + g + 1
print("4.1: worked example reproduced; span bound holds on four trees")

def stable(T, x):
    for k, e in enumerate(T.edges[1:], 1):
        bp = T.W[T.edges[k-1]][1]; ae = T.W[e][0]; Nb = T.Nb(bp)
        # (x, x + 2 q^ae] contains a point of (1/Nb) Z ?
        lo = x*Nb; hi = (x + 2*T.q**ae)*Nb
        if math.floor(hi) > math.floor(lo) or (hi == math.floor(hi) and hi > lo): return False
    return True

def rand_x(): return Fr(rnd.randrange(10**12), 10**12)
def rand_t(): return 1 + Fr(rnd.randrange(10**9 + 1), 10**9)

for (q, M, d, g, r0) in [(Fr(1, 2), 3, 2, 11, 2), (Fr(2, 3), 2, 2, 18, 2)]:
    T = Tree(q, M, d, g, r0)
    bound = 4*T.kappa*T.c*q**(g+1)
    uns = 0; trials = 3000
    for _ in range(trials):
        x = rand_x()
        st = stable(T, x)
        uns += not st
        t = rand_t()
        for e in T.edges:
            a, b = T.W[e]
            pts = [x] + [x + t*q**n for n in range(a, b+1)]
            labs = [T.J(b, z) for z in pts]
            assert len(set(labs)) == len(labs)                                # 4.3
            if st:
                for f in T.edges[:T.edges.index(e)]:
                    for z in pts[1:]: assert T.J(T.W[f][1], z) == T.J(T.W[f][1], x)   # 4.2
    assert uns/trials <= bound + 0.03, (uns/trials, bound)
    print(f"4.2/4.3 (q={q}, M={M}, d={d}, g={g}): labels as claimed for {trials} random (x, t); "
          f"unstable fraction {uns/trials:.3f} <= bound {float(bound):.3f}")

# ---- 5.2, 6.1, 7.3 with lazy tables
class Tables:
    def __init__(s, T, p): s.T, s.p, s.S, s.Tl = T, p, {}, {}
    def route_entry(s, e, lab):
        k = (e, lab)
        if k not in s.S: s.S[k] = rnd.random() < 0.5
        return s.S[k]
    def term(s, L, lab):
        k = (L, lab)
        if k not in s.Tl: s.Tl[k] = rnd.random() < s.p
        return s.Tl[k]
    def route(s, z, start=()):
        P = start; T = s.T; defaults = []
        while len(P) < T.d:
            ch = None
            for i in range(1, T.M):
                e = P + (i,)
                if s.route_entry(e, T.J(T.W[e][1], z)): ch = i; break
            if ch is None: ch = T.M; defaults.append(P)
            P = P + (ch,)
        return P, defaults
    def inB(s, z):
        L, _ = s.route(z); return s.term(L, s.T.J(s.T.W[L][1], z))
    def Q(s, i, U, z):
        T = s.T; e = U + (i,)
        if not s.route_entry(e, T.J(T.W[e][1], z)): return False
        L, _ = s.route(z, e); return s.term(L, T.J(T.W[L][1], z))

def run61(q, M, d, g, r0, p, trials):
    T = Tree(q, M, d, g, r0)
    fails = 0; n = 0; implied = 0
    while n < trials:
        x = rand_x()
        if not stable(T, x): continue
        tb = Tables(T, p)
        L, defs = tb.route(x)
        if not defs: continue
        U = defs[0]; h = T.d - len(U); r = T.r[h]; t = rand_t()
        allfail = True
        for i in range(1, M):
            a, b = T.W[U + (i,)]
            for nn in range(a, b+1):
                y = x + t*q**nn
                if tb.Q(i, U, y):
                    allfail = False
                    assert tb.inB(y); implied += 1                              # (5.6)
        fails += allfail; n += 1
    return T, fails/n, implied

for (q, M, d, g, r0, p) in [(Fr(1, 2), 3, 2, 11, 1, 0.3), (Fr(2, 3), 2, 2, 18, 1, 0.5)]:
    trials = 4000
    T, est, implied = run61(q, M, d, g, r0, p, trials)
    # every first-default vertex here has height 1 or 2; compute the mixture prediction separately per height
    print(f"5.2: {implied} successful local tests, all points in B (q={q}, M={M})")
# exact per-height comparison for 6.1: condition on the height of the first default vertex
def run61h(q, M, d, g, r0, p, trials, hwant):
    T = Tree(q, M, d, g, r0); fails = n = 0
    while n < trials:
        x = rand_x()
        if not stable(T, x): continue
        tb = Tables(T, p); L, defs = tb.route(x)
        if not defs or T.d - len(defs[0]) != hwant: continue
        U = defs[0]; t = rand_t(); allfail = True
        for i in range(1, M):
            a, b = T.W[U + (i,)]
            for nn in range(a, b+1):
                if tb.Q(i, U, x + t*q**nn): allfail = False; break
            if not allfail: break
        fails += allfail; n += 1
    r = T.r[hwant]; pred = (1 - p/2)**((M-1)*r)
    return fails/n, pred, n
for (q, M, d, g, r0, p, h) in [(Fr(1, 2), 3, 2, 11, 1, 0.3, 1), (Fr(1, 2), 2, 2, 10, 1, 0.3, 2), (Fr(2, 3), 2, 2, 18, 1, 0.5, 1)]:
    est, pred, n = run61h(q, M, d, g, r0, p, 6000, h)
    se = math.sqrt(pred*(1-pred)/n)
    assert abs(est - pred) < 4*se, (est, pred, se)
    print(f"6.1: q={q}, M={M}, first default at height {h}: P(all fail) ~ {est:.4f} vs (1-p/2)^((M-1)r) = {pred:.4f} (n={n}, se={se:.4f})")

# ---- 7.3: tests constant between crossing times; count of representatives
q, M, d, g, r0, p = Fr(1, 2), 3, 2, 11, 1, 0.3
T = Tree(q, M, d, g, r0); checks = 0; maxratio = 0
while checks < 300:
    x = rand_x()
    if not stable(T, x): continue
    tb = Tables(T, p); L, defs = tb.route(x)
    if not defs: continue
    U = defs[0]; h = T.d - len(U); r = T.r[h]
    if h != 1: continue      # at height 2 the crossing count is ~ q^(-2 r_2) = 2^72: too many to list
    times = set()
    tested = []
    for i in range(1, M):
        e = U + (i,); bs = T.bstar(e); Nl = T.Nb(bs); a, b = T.W[e]
        for nn in range(a, b+1):
            tested.append((i, nn)); qn = q**nn
            lo = math.ceil((x + qn)*Nl); hi = math.floor((x + 2*qn)*Nl)
            for k in range(lo, hi+1): times.add((Fr(k, Nl) - x)/qn)
    listed = sorted({Fr(1), Fr(2)} | {t for t in times if 1 < t < 2})
    reps = listed + [(u + v)/2 for u, v in zip(listed, listed[1:])]
    c = float(T.c); D = 3 + 2*(M-1)*r*(1 + 2*c*float(q)**(-2*r))
    assert len(reps) <= D; maxratio = max(maxratio, len(reps)/D)
    # random t: outcomes equal to those at the representative of its interval
    for _ in range(5):
        t = rand_t()
        k = max(j for j, u in enumerate(listed) if u <= t)
        tau = t if listed[k] == t else (listed[k] + listed[k+1])/2
        for i, nn in tested:
            assert tb.Q(i, U, x + t*q**nn) == tb.Q(i, U, x + tau*q**nn)
    checks += 1
print(f"7.3: on 300 stable base points whose first default vertex has height 1, local tests at 1500 random dilations equal those at the"
      f" representative; #representatives <= D_(M,q)(r) (max ratio {maxratio:.3f})")
