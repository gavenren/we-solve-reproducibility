"""Independent check of Lemma 3.3 of Rizzoli--Thomas (arXiv:2609.01367), the computational input
for their affine counterexamples to the Burness--Giudici common-neighbour conjecture.

U0 = F_3^9 = M_3(F_3). D = sign changes of entries with an even number of sign changes in every row
and every column (|D| = 16). E = (S3 x S3):C2 acting by row/column permutations and transposition.
L0 = D:E, |L0| = 1152. We enumerate L0 as the 16*36*2 maps M -> S o (P M Q^T)^(t), check it is a
group of order 1152 acting faithfully, find the regular orbits, and test the sumset claims:
  (a) L0 is irreducible on U0 (no proper nonzero invariant subspace),
  (b) exactly two regular orbits, those of u1 and u2,
  (c) O1+O1 = U0 and |U0 minus (O2+O2)| = 32,
  (d) the all-ones matrix 1 lies in Os+Ot iff s = t = 1,
  (e) 1 itself is not a regular vector.
Then for G1 = G0 wr C3 (product action) the vertices 0 and 1 are nonadjacent with no common
neighbour (deduction written out in the report).
"""
import itertools, numpy as np

idx = lambda M: int(sum(int(x) * 3**k for k, x in enumerate(M.flatten())))
def vec(n):
    a = []
    for _ in range(9): a.append(n % 3); n //= 3
    return np.array(a).reshape(3, 3)

signs = []
for top in itertools.product([1, -1], repeat=4):
    S = np.ones((3, 3), int)
    S[0, 0], S[0, 1], S[1, 0], S[1, 1] = top
    S[0, 2] = S[0, 0]*S[0, 1]; S[1, 2] = S[1, 0]*S[1, 1]
    S[2, 0] = S[0, 0]*S[1, 0]; S[2, 1] = S[0, 1]*S[1, 1]; S[2, 2] = S[0, 2]*S[1, 2]
    assert all(np.prod(S, axis=0) == 1) and all(np.prod(S, axis=1) == 1)
    signs.append(S)
perms = list(itertools.permutations(range(3)))
N = 3**9
allv = np.array([vec(n) for n in range(N)])              # N x 3 x 3
weights = 3**np.arange(9)
def act(S, r, c, t, V):                                    # V: K x 3 x 3
    W = V[:, list(r), :][:, :, list(c)]
    if t: W = W.transpose(0, 2, 1)
    W = (W * S) % 3
    return W.reshape(len(V), 9) @ weights
maps = []
for S in signs:
    for r in perms:
        for c in perms:
            for t in (0, 1):
                maps.append(act(S, r, c, t, allv))
maps = np.array(maps)                                      # 1152 x N, permutation images
uniq = {m.tobytes() for m in maps}
print("distinct maps:", len(uniq))
# closure check on a sample of products
mapset = uniq
rng = np.random.default_rng(0)
for _ in range(300):
    a, b = rng.integers(0, len(maps), 2)
    assert maps[a][maps[b]].tobytes() in mapset
print("closed under composition (300 random products): ok")
ident = np.arange(N)
stab = (maps == ident).sum(axis=0)                         # stabiliser order of each vector
regular = np.where(stab == 1)[0]
orbit_of = -np.ones(N, int); orbits = []
for v in regular:
    if orbit_of[v] < 0:
        orb = np.unique(maps[:, v]); orbit_of[orb] = len(orbits); orbits.append(orb)
print("number of regular orbits:", len(orbits), "sizes:", [len(o) for o in orbits])
u1 = idx(np.array([[0,1,2],[1,0,1],[1,1,1]])); u2 = idx(np.array([[0,0,2],[0,1,1],[1,1,1]]))
O1 = orbits[orbit_of[u1]]; O2 = orbits[orbit_of[u2]]
assert orbit_of[u1] != orbit_of[u2]
def sumset(A, B):
    VA = allv[A].reshape(len(A), 9); VB = allv[B].reshape(len(B), 9)
    out = np.zeros(N, bool)
    for x in VA:
        out[((VB + x) % 3) @ weights] = True
    return out
s11, s22, s12 = sumset(O1, O1), sumset(O2, O2), sumset(O1, O2)
one = idx(np.ones((3, 3), int))
print("O1+O1 = U0:", s11.all(), "; |U0 \\ (O2+O2)| =", int((~s22).sum()))
print("1 in O1+O1:", s11[one], " 1 in O2+O2:", s22[one], " 1 in O1+O2:", s12[one])
print("stabiliser order of 1:", int(stab[one]), "(regular iff 1)")
# irreducibility: invariant subspaces are spanned by orbits; check the span of every orbit of a
# nonzero vector is the whole space (rank 9 over F_3)
def rank3(M):
    M = M.copy() % 3; r = 0
    for col in range(M.shape[1]):
        piv = [i for i in range(r, len(M)) if M[i, col] % 3]
        if not piv: continue
        M[[r, piv[0]]] = M[[piv[0], r]]
        M[r] = (M[r] * (1 if M[r, col] == 1 else 2)) % 3
        for i in range(len(M)):
            if i != r and M[i, col]: M[i] = (M[i] - M[i, col] * M[r]) % 3
        r += 1
    return r
seen = np.zeros(N, bool); minrank = 9
for v in range(1, N):
    if not seen[v]:
        orb = np.unique(maps[:, v]); seen[orb] = True
        minrank = min(minrank, rank3(allv[orb].reshape(len(orb), 9)))
print("minimum rank of the span of a nonzero orbit:", minrank, "(9 means irreducible)")
