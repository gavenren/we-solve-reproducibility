"""Independent check of Tsujie, 'A counterexample to Terao's conjecture for free hyperplane
arrangements over F_121' (arXiv:2611.35004v1).  Pure Python, exact arithmetic in F_121.

A_{p1}: 27 lines over F_11 (psi -> 5);  A_{p2}: 27 lines over F_121 (psi -> s, s^2+4s+9=0).
Checks: (1) both have 27 distinct lines; (2) the identity bijection of factors is an
isomorphism of intersection lattices (same multiple points with the same line sets);
(3) A_{p2} is free with exponents (1,13,13) by Saito's criterion (two degree-13 derivations
whose determinant with the Euler derivation is a nonzero polynomial, of degree 27);
(4) A_{p1} is not free: it is defined over F_11, so the Frobenius derivation (x^11,y^11,z^11)
lies in D(A_{p1}) in degree 11 and is not a multiple of the Euler derivation; freeness with
the lattice-determined exponents (1,13,13) would force D(A)_11 = S_10 * Euler.  We also
compute dim D(A)_d for d = 11..13 for both arrangements."""
import random, itertools
P = 11
# F_121 = F_11[s]/(s^2+4s+9); element a+b*s encoded as a+11b
def add(u, v): return (u % P + v % P) % P + 11*((u//P + v//P) % P)
def neg(u): return (-(u % P)) % P + 11*((-(u//P)) % P)
def sub(u, v): return add(u, neg(v))
def mul(u, v):
    a, b = u % P, u//P; c, d = v % P, v//P
    # (a+bs)(c+ds) = ac + (ad+bc)s + bd s^2, s^2 = -4s-9
    r0 = a*c - 9*b*d; r1 = a*d + b*c - 4*b*d
    return r0 % P + 11*(r1 % P)
MUL = [[mul(u, v) for v in range(121)] for u in range(121)]
INV = [0]*121
for u in range(1, 121):
    for v in range(1, 121):
        if MUL[u][v] == 1: INV[u] = v
assert all(INV[u] for u in range(1, 121))
def pw(u, k):
    r = 1
    for _ in range(k): r = MUL[r][u]
    return r
S = 11  # the element s
assert add(add(MUL[S][S], MUL[4][S]), 9) == 0

def lines(psi):
    q = lambda k: pw(psi, k)
    one = 1; m = neg
    L = [(1,0,0),(0,1,0),(0,0,1),
         (1,m(1),0),(0,1,m(1)),(m(q(1)),0,1),
         (1,0,m(1)),(m(q(1)),1,0),(0,m(q(1)),1),
         (1,m(1),1),(q(1),1,m(1)),(m(q(1)),q(1),1),
         (1,m(q(2)),1),(q(1),1,m(q(2))),(m(q(3)),q(1),1),
         (1,m(q(2)),q(2)),(q(3),1,m(q(2))),(m(q(3)),q(3),1),
         (1,q(1),m(q(1))),(m(q(2)),1,q(1)),(q(2),m(q(2)),1),
         (1,q(1),m(q(3))),(m(q(4)),1,q(1)),(q(2),m(q(4)),1),
         (1,q(3),m(q(3))),(m(q(4)),1,q(3)),(q(4),m(q(4)),1)]
    return L

def normalize(v):
    for x in v:
        if x:
            i = INV[x]; return tuple(MUL[i][y] for y in v)
    return None
def cross(a, b):
    return (sub(MUL[a[1]][b[2]], MUL[a[2]][b[1]]), sub(MUL[a[2]][b[0]], MUL[a[0]][b[2]]),
            sub(MUL[a[0]][b[1]], MUL[a[1]][b[0]]))
def lattice(L):
    pts = {}
    for i, j in itertools.combinations(range(len(L)), 2):
        pts.setdefault(normalize(cross(L[i], L[j])), set()).update((i, j))
    return sorted(tuple(sorted(s)) for s in pts.values())

A1, A2 = lines(5), lines(S)
assert len({normalize(l) for l in A1}) == 27 and len({normalize(l) for l in A2}) == 27
L1, L2 = lattice(A1), lattice(A2)
mult = lambda L: sorted(len(s) for s in L if len(s) > 2)
print("(1) 27 distinct lines in each arrangement: OK")
print("(2) lattices equal under the identity bijection:", L1 == L2,
      "| points:", len(L1), "| multiple points (size>2) multiplicities:", mult(L1))
assert L1 == L2
b2 = sum(len(s) - 1 for s in L1)
assert b2 == 195   # chi(t) = t^3 - 27 t^2 + 195 t - 169 = (t-1)(t-13)^2
print("    characteristic polynomial t^3 - 27t^2 + %d t - 169 = (t-1)(t-13)^2" % b2)

# polynomials: dict monomial(exponent tuple)->coef; degree-d monomials list
def monos(d): return [(i, j, d-i-j) for i in range(d+1) for j in range(d+1-i)]
def solve_D(L, d):
    """Return a basis (list of vectors over F_121) of D(A)_d, coefficient vectors of (f1,f2,f3)."""
    M = monos(d); n = len(M); idx = {m: k for k, m in enumerate(M)}
    rows = []
    for (a, b, c) in L:
        # parametrize H = ker(a x + b y + c z): pick two basis vectors of H
        basis = []
        for e in [(1,0,0),(0,1,0),(0,0,1)]:
            pass
        # kernel of a 1x3 matrix
        if a:
            ia = INV[a]; v1 = (neg(MUL[ia][b]), 1, 0); v2 = (neg(MUL[ia][c]), 0, 1)
        elif b:
            ib = INV[b]; v1 = (1, 0, 0); v2 = (0, neg(MUL[ib][c]), 1)
        else:
            v1 = (1, 0, 0); v2 = (0, 1, 0)
        # x = v1[0] u + v2[0] w etc.; monomial x^i y^j z^k restricted -> binary form in (u,w) of degree d
        # precompute expansion of each monomial
        def lin_pow(c1, c2, k):  # (c1 u + c2 w)^k as list of coefficients of u^(k-t) w^t
            res = [1]
            for _ in range(k):
                new = [0]*(len(res)+1)
                for t, r in enumerate(res):
                    new[t] = add(new[t], MUL[r][c1]); new[t+1] = add(new[t+1], MUL[r][c2])
                res = new
            return res
        X = [lin_pow(v1[0], v2[0], k) for k in range(d+1)]
        Y = [lin_pow(v1[1], v2[1], k) for k in range(d+1)]
        Z = [lin_pow(v1[2], v2[2], k) for k in range(d+1)]
        def restrict(m):
            i, j, k = m
            out = [0]*(d+1)
            for t1, c1 in enumerate(X[i]):
                if not c1: continue
                for t2, c2 in enumerate(Y[j]):
                    if not c2: continue
                    c12 = MUL[c1][c2]
                    for t3, c3 in enumerate(Z[k]):
                        if c3: out[t1+t2+t3] = add(out[t1+t2+t3], MUL[c12][c3])
            return out
        R = [restrict(m) for m in M]
        coeffs = (a, b, c)
        for t in range(d+1):
            row = [0]*(3*n)
            for comp in range(3):
                if not coeffs[comp]: continue
                for k in range(n):
                    if R[k][t]: row[comp*n+k] = MUL[coeffs[comp]][R[k][t]]
            rows.append(row)
    # nullspace by Gaussian elimination
    ncol = 3*n; piv = []; r = 0; Mx = [row[:] for row in rows]
    for col in range(ncol):
        pr = next((i for i in range(r, len(Mx)) if Mx[i][col]), None)
        if pr is None: continue
        Mx[r], Mx[pr] = Mx[pr], Mx[r]
        iv = INV[Mx[r][col]]; Mx[r] = [MUL[iv][x] for x in Mx[r]]
        for i in range(len(Mx)):
            if i != r and Mx[i][col]:
                f = Mx[i][col]; Mx[i] = [sub(x, MUL[f][y]) for x, y in zip(Mx[i], Mx[r])]
        piv.append(col); r += 1
        if r == len(Mx): break
    free = [c for c in range(ncol) if c not in set(piv)]
    basis = []
    for fc in free:
        v = [0]*ncol; v[fc] = 1
        for i, pc in enumerate(piv): v[pc] = neg(Mx[i][fc])
        basis.append(v)
    return M, basis

def evalpoly(M, coeffs, pt):
    tot = 0
    for (i, j, k), c in zip(M, coeffs):
        if c: tot = add(tot, MUL[c][MUL[pw(pt[0], i)][MUL[pw(pt[1], j)][pw(pt[2], k)]]])
    return tot

for name, L in (("A_p1", A1), ("A_p2", A2)):
    dims = {}
    for d in (11, 12, 13):
        M, B = solve_D(L, d); dims[d] = len(B)
    euler = {d: (d+1)*d//2 for d in (11, 12, 13)}   # dim S_{d-1}
    print(f"dim D({name})_d for d=11,12,13: {dims[11]}, {dims[12]}, {dims[13]}"
          f"   (S_(d-1)*Euler alone: {euler[11]}, {euler[12]}, {euler[13]})")
    if name == "A_p1":
        assert dims[11] > euler[11]
        # Frobenius derivation is in D(A_p1)
        for (a, b, c) in L:
            assert all(x < 11 for x in (a, b, c))
        print("(4) A_p1 is defined over F_11; D(A_p1)_11 is strictly larger than S_10*Euler,"
              " so A_p1 is not free with exponents (1,13,13), hence not free")
    else:
        assert dims[11] == euler[11] and dims[12] == euler[12] and dims[13] == euler[13] + 2
        M, B = solve_D(L, 13)
        rnd = random.Random(1)
        n = len(M)
        for attempt in range(20):
            t1 = [0]*(3*n); t2 = [0]*(3*n)
            for v in B:
                c1, c2 = rnd.randrange(121), rnd.randrange(121)
                t1 = [add(x, MUL[c1][y]) for x, y in zip(t1, v)]
                t2 = [add(x, MUL[c2][y]) for x, y in zip(t2, v)]
            pt = (rnd.randrange(121), rnd.randrange(121), rnd.randrange(121))
            f = [[evalpoly(M, t[k*n:(k+1)*n], pt) for k in range(3)] for t in (t1, t2)]
            E = list(pt)
            m3 = [E, f[0], f[1]]
            det = sub(add(add(MUL[m3[0][0]][sub(MUL[m3[1][1]][m3[2][2]], MUL[m3[1][2]][m3[2][1]])],
                          MUL[m3[0][1]][sub(MUL[m3[1][2]][m3[2][0]], MUL[m3[1][0]][m3[2][2]])]),
                      MUL[m3[0][2]][sub(MUL[m3[1][0]][m3[2][1]], MUL[m3[1][1]][m3[2][0]])]), 0)
            if det:
                print("(3) A_p2 free with exponents (1,13,13): Saito determinant nonzero at a point;"
                      " dim D_13 = S_12*Euler + 2")
                break
        else:
            raise SystemExit("Saito determinant vanished at all sampled points")
print("Conclusion: same intersection lattice, A_p2 free, A_p1 not free -> Terao's conjecture fails over F_121")
