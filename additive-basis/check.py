"""Small-case checks for Keevash, 'A proof of the Additive Basis Conjecture' (arXiv:2612.28575v1).

(a) Theorem 1.1: for 2(p-1) bases of F_p^n there is S of (p-1)n of the vectors with Sigma(S) = F_p^n.
    Exhaustive over all multisets of 2(p-1) bases for (p,n) = (3,2); random + structured for
    (3,3), (5,2), (7,2).
(b) Lemma 2.3 in A(E) = F_q[x_e]/(x_e^2), q = p: for 1 <= j < p and 2d + j - 1 < |supp L|,
    ker(L^j on degree d) = L^(p-j) * A_(d-p+j); random L, all relevant d, j.
(c) Corollary 1.3: perk(M^[p-1]) >= ceil(r(E)/2) for random small matrices, with r(E) computed by
    brute force as the max size of a union of 2(p-1) disjoint independent sets.
"""
import itertools, random
from math import comb

def vecs(p, n): return list(itertools.product(range(p), repeat=n))
def rank(rows, p):
    M = [list(r) for r in rows]; rk = 0; ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], p-2, p)
        M[rk] = [x*inv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p:
                f = M[i][c]; M[i] = [(a - f*b) % p for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk
def bases(p, n):
    return [B for B in itertools.combinations(vecs(p, n), n) if rank(B, p) == n]
def sums_cover(S, p, n):
    reach = {tuple([0]*n)}
    for v in S:
        reach |= {tuple((a+b) % p for a, b in zip(r, v)) for r in reach}
        if len(reach) == p**n: return True
    return len(reach) == p**n
def has_S(E, p, n):
    for S in itertools.combinations(range(len(E)), (p-1)*n):
        if sums_cover([E[i] for i in S], p, n): return True
    return False

# (a)
p, n = 3, 2; Bs = bases(p, n); cnt = 0
for combo in itertools.combinations_with_replacement(range(len(Bs)), 4):
    E = [v for i in combo for v in Bs[i]]
    assert has_S(E, p, n), combo
    cnt += 1
print(f"(a) p=3, n=2: all {cnt} multisets of 4 bases (of {len(Bs)} bases) contain S of size 4 with Sigma(S)=F_3^2")
rnd = random.Random(5)
for (p, n, trials) in [(3, 3, 300), (5, 2, 300), (7, 2, 60)]:
    Bs = bases(p, n)
    for t in range(trials):
        if t == 0: chosen = [Bs[0]] * (2*(p-1))                      # all bases equal
        elif t == 1: chosen = [Bs[0]] * (2*(p-1) - 1) + [Bs[-1]]
        else: chosen = [rnd.choice(Bs) for _ in range(2*(p-1))]
        E = [v for B in chosen for v in B]; rnd.shuffle(E)
        assert has_S(E, p, n), (p, n, chosen)
    print(f"(a) p={p}, n={n}: {trials} instances of 2(p-1) bases (incl. all-equal) contain S of size (p-1)n")
# sanity: with fewer vectors than (p-1)n no S can exist, so the size is necessary
assert not sums_cover([(1, 0)]*1 + [(0, 1)]*2, 3, 2)

# (b) squarefree algebra over F_p; elements = dict frozenset -> coeff
def mul_lin(L, z, p):
    out = {}
    for I, c in z.items():
        for e, a in L.items():
            if e in I: continue
            J = I | {e}; out[J] = (out.get(J, 0) + a*c) % p
    return {k: v for k, v in out.items() if v}
def power(L, j, p, m):
    z = {frozenset(): 1}
    for _ in range(j): z = mul_lin(L, z, p)
    return z
def mat_rank(cols, p): return rank(cols, p) if cols else 0
checked = 0
for p in (3, 5):
    for m in range(3, 9):
        for trial in range(3):
            supp = rnd.sample(range(m), rnd.randint(1, m))
            L = {e: rnd.randrange(1, p) for e in supp}
            for j in range(1, p):
                for d in range(0, m+1):
                    if not (2*d + j - 1 < len(supp)): continue
                    mons_d = [frozenset(c) for c in itertools.combinations(range(m), d)]
                    mons_t = [frozenset(c) for c in itertools.combinations(range(m), d+j)]
                    idx = {mo: i for i, mo in enumerate(mons_t)}
                    # matrix of L^j: A_d -> A_{d+j}
                    Lj = power(L, j, p, m)
                    def apply(z, P):
                        out = {}
                        for I, c in z.items():
                            for J, a in P.items():
                                if I & J: continue
                                K = I | J; out[K] = (out.get(K, 0) + a*c) % p
                        return {k: v for k, v in out.items() if v}
                    cols = []
                    for mo in mons_d:
                        img = apply({mo: 1}, Lj); col = [0]*len(mons_t)
                        for K, v in img.items(): col[idx[K]] = v
                        cols.append(col)
                    ker_dim = len(mons_d) - mat_rank(cols, p)
                    # image of L^(p-j) on A_(d-p+j)
                    dd = d - p + j
                    if dd < 0: im_dim = 0
                    else:
                        Lpj = power(L, p-j, p, m); idxd = {mo: i for i, mo in enumerate(mons_d)}
                        cols2 = []
                        for mo in (frozenset(c) for c in itertools.combinations(range(m), dd)):
                            img = apply({mo: 1}, Lpj); col = [0]*len(mons_d)
                            for K, v in img.items(): col[idxd[K]] = v
                            cols2.append(col)
                        im_dim = mat_rank(cols2, p)
                        # containment L^(p-j)A ⊆ ker L^j holds since L^p = 0; check it explicitly once
                        assert all(not apply(apply({mo: 1}, Lpj), Lj) for mo in
                                   (frozenset(c) for c in itertools.combinations(range(m), dd)))
                    assert ker_dim == im_dim, (p, m, L, j, d, ker_dim, im_dim)
                    checked += 1
print(f"(b) Lemma 2.3: {checked} cases (p in {{3,5}}, |E| <= 8, random L, all j, all d with 2d+j-1<|supp L|):"
      f" dim ker L^j = dim L^(p-j)A_(d-p+j)")

# (c)
def perm_mod(A, p):
    k = len(A)
    if k == 0: return 1
    tot = 0
    for perm in itertools.permutations(range(k)):
        pr = 1
        for i in range(k):
            pr = pr * A[i][perm[i]] % p
            if not pr: break
        tot += pr
    return tot % p
def perk(M, p):
    R, C = len(M), len(M[0]); best = 0
    for k in range(1, min(R, C)+1):
        found = False
        for rows in itertools.combinations(range(R), k):
            for cols in itertools.combinations(range(C), k):
                if perm_mod([[M[r][c] for c in cols] for r in rows], p): found = True; break
            if found: break
        if found: best = k
        else: break   # if no k x k nonzero permanent, Laplace expansion: no larger either
    return best
def r_of(E, p, n, t):
    # max size of union of t disjoint independent subsets = max over assignments (brute force)
    best = 0; m = len(E)
    for lab in itertools.product(range(t+1), repeat=m):     # label 0 = unused
        ok = True; size = 0
        for c in range(1, t+1):
            part = [E[i] for i in range(m) if lab[i] == c]
            if part and rank(part, p) < len(part): ok = False; break
            size += len(part)
        if ok: best = max(best, size)
    return best
cnt = 0
for (p, n, m) in [(3, 2, 5), (3, 2, 6), (3, 3, 5), (5, 2, 4)]:
    for _ in range(8):
        E = [tuple(rnd.randrange(p) for _ in range(n)) for _ in range(m)]
        M = [[E[c][i] for c in range(m)] for i in range(n) for _ in range(p-1)]
        r = r_of(E, p, n, 2*(p-1)); pk = perk(M, p)
        assert pk >= -(-r // 2), (E, r, pk)
        cnt += 1
print(f"(c) Corollary 1.3: perk(M^[p-1]) >= ceil(r(E)/2) on {cnt} random matrices (p=3,5; n=2,3; up to 6 columns)")

# (d) control: at the boundary 2d + j - 1 = |supp L| the identity of Lemma 2.3 can fail
def kdim(L, j, d, m, p):
    def apply(z, P):
        out = {}
        for I, c in z.items():
            for J, a in P.items():
                if I & J: continue
                K = I | J; out[K] = (out.get(K, 0) + a*c) % p
        return {k: v for k, v in out.items() if v}
    def dimimg(P, dsrc, dtgt):
        if dsrc < 0: return 0
        mt = {mo: i for i, mo in enumerate(frozenset(c) for c in itertools.combinations(range(m), dtgt))}
        cols = []
        for c in itertools.combinations(range(m), dsrc):
            col = [0]*len(mt)
            for K, v in apply({frozenset(c): 1}, P).items(): col[mt[K]] = v
            cols.append(col)
        return mat_rank(cols, p)
    ker = comb(m, d) - dimimg(power(L, j, p, m), d, d+j)
    return ker, dimimg(power(L, p-j, p, m), d-p+j, d)
fails = []
for p in (3, 5):
    for s in range(1, 7):
        L = {e: 1 for e in range(s)}
        for j in range(1, p):
            if (s - j + 1) % 2: continue
            d = (s - j + 1)//2
            if d < 0: continue
            k, im = kdim(L, j, d, s, p)
            if k != im: fails.append((p, s, j, d, k, im))
assert fails
print(f"(d) control: at the boundary 2d+j-1 = |supp L| the kernel is strictly larger in {len(fails)} cases, e.g."
      f" p={fails[0][0]}, |supp L|={fails[0][1]}, j={fails[0][2]}, d={fails[0][3]}: dim ker {fails[0][4]} vs {fails[0][5]}")

# (e) sharpness example (40) of §6: V = F_p, m copies of 1, L = sum x_e:
#     min{d : Ann_d(F_p L) != 0} = min{ceil(m/2), p-1}
for p in (3, 5, 7):
    for m in range(1, 11):
        L = {e: 1 for e in range(m)}
        dmin = next(d for d in range(0, m+1) if kdim(L, 1, d, m, p)[0] > 0)
        assert dmin == min(-(-m//2), p-1), (p, m, dmin)
print("(e) sharpness (40): min{d : Ann_d != 0} = min{ceil(m/2), p-1} for p = 3, 5, 7 and m = 1..10")
