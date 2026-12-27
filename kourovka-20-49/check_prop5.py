"""Independent re-implementation (from the paper's definitions only) of the finite check
in N. Abdul-Hadi, 'A finite group of exponent 240 with no two-generated subgroup of
exponent 240 (Kourovka 20.49)', Zenodo 25333241: Proposition 5, plus the two scalar facts
used in the proof of Theorem 1. The author's C++ verifier and Lean files were not used."""
import numpy as np
from collections import deque

# F4 = {0,1,w,w+1} coded 0..3, addition = xor, w^2 = w+1
def fmul(a, b):
    r = 0
    for i in range(2):
        if (b >> i) & 1:
            r ^= a << i
    if r & 4:
        r ^= 0b111          # reduce w^2 = w + 1
    return r
MUL = [[fmul(a, b) for b in range(4)] for a in range(4)]
assert MUL[2][2] == 3 and MUL[2][3] == 1

def unpack(c): return [(c >> (2*i)) & 3 for i in range(4)]       # a,b,c,d row-major
def pack(e): return e[0] | e[1] << 2 | e[2] << 4 | e[3] << 6
def mm(x, y):
    a, b, c, d = unpack(x); e, f, g, l = unpack(y)
    return pack([MUL[a][e] ^ MUL[b][g], MUL[a][f] ^ MUL[b][l], MUL[c][e] ^ MUL[d][g], MUL[c][f] ^ MUL[d][l]])
def det(x):
    a, b, c, d = unpack(x); return MUL[a][d] ^ MUL[b][c]
MM = np.array([[mm(x, y) for y in range(256)] for x in range(256)], dtype=np.int64)
DET = np.array([det(x) for x in range(256)])
I = 65
S = [h for h in range(256) if DET[h] == 1]
assert len(S) == 60 and I in S
sidx = {h: i for i, h in enumerate(S)}
INV = {h: next(j for j in S if MM[h, j] == I) for h in S}

# orbits of S under left multiplication by 47
rho = {}
for h in S:
    orb, x = [h], MM[47, h]
    while x != h:
        orb.append(x); x = MM[47, x]
    rho[h] = min(orb)
rows = sorted(set(rho.values()))
print("orbit representatives:", rows)
TAB = """20 00000000000000000007881000 00000000000000000000000000
21 00000000000000000007800000 00000000000000000000000000
22 46202200000042000007881000 0000000000000007a2b004c860
23 08aae4756eaaa102d4d7800000 00000000000000000000000000
44 04402002010102100007800400 0000000000000000008004c860
45 38824058040430600007840c01 00000000000000000000000000
46 2e63a14e12e5bf1a9e67840c01 6aaaa0820080c2880000000000
47 5b3d0bb8f2e38b5cb2b7800400 0000000000000000008004c860
56 66610372770421005584840811 0000000000000006543004c860
57 459f6264060266679eb4840811 5d550a0081010a96543004c860
58 710283f1b1475a2d9ab4881010 04a6802a9846685dbe5004c860
59 4f25279198889e18cfe4881010 0495802a9826583a1ce0000000"""
Mtab = {}
for line in TAB.splitlines():
    k, m0, m2 = line.split()
    Mtab[(int(k), 0)] = int(m0, 16); Mtab[(int(k), 1)] = 0; Mtab[(int(k), 2)] = int(m2, 16)
assert sorted({k for k, _ in Mtab}) == rows
bit = lambda M, i: (M >> i) & 1
pairs = [(i, l) for i in range(8) for l in range(i + 1, 8)]
sing = [x for x in range(1, 256) if DET[x] == 0]
assert len(sing) == 75
singidx = {x: a for a, x in enumerate(sing)}

N = 256 * 60
vid = lambda A, h: A * 60 + sidx[h]
VA = np.repeat(np.arange(256), 60); VH = np.array(S * 256)
X = [(I, I), (0, 45), (0, 47)]
assert all(x[1] in sidx for x in X)
# right multiplication by x_j, left multiplication by q
RIGHT = np.array([[vid(MM[VH[g], B] ^ VA[g], MM[VH[g], hj]) for g in range(N)] for (B, hj) in X])
def c_val(A, h, j):
    Y = MM[INV[h], A]; y = [bit(Y, i) for i in range(8)]; M = Mtab[(rho[h], j)]
    v = (y[0] ^ y[1]) if j == 0 else 0
    return (v + 2 * sum(bit(M, m) * y[i] * y[l] for m, (i, l) in enumerate(pairs))) % 4
C = np.array([[c_val(VA[g], VH[g], j) for g in range(N)] for j in range(3)], dtype=np.int64)
def b_val(t, h, j):
    if t == 0 or DET[t] != 0: return 0
    return bit(Mtab[(rho[h], j)], 28 + singidx[MM[INV[h], t]])
Bt = {}  # Bt[t] = array over (j, hidx)
for t in range(256):
    Bt[t] = np.array([[b_val(t, h, j) for h in S] for j in range(3)], dtype=np.int64)
# BFS spanning tree of the Cayley digraph from the identity (0, I)
root = vid(0, I); par = -np.ones(N, dtype=np.int64); pj = -np.ones(N, dtype=np.int64)
order = [root]; seen = np.zeros(N, bool); seen[root] = True; dq = deque([root])
while dq:
    g = dq.popleft()
    for j in range(3):
        v = RIGHT[j, g]
        if not seen[v]:
            seen[v] = True; par[v] = g; pj[v] = j; order.append(v); dq.append(v)
assert seen.all()
order = np.array(order)
# layers for vectorised potential propagation
depth = np.zeros(N, dtype=np.int64)
for v in order[1:]: depth[v] = depth[par[v]] + 1
layers = [order[depth[order] == d] for d in range(1, depth.max() + 1)]

qs = [(r, s) for s in S if MM[s, s] == I for r in range(256) if not (s == I and DET[r] != 0)]
print("bad q tested:", len(qs))
assert len(qs) == 3916
Hidx = np.array([sidx[h] for h in VH])
edges = ok_edges = ok_orbit = 0
for (r, s) in qs:
    t = r ^ MM[s, r]
    # left multiplication by q: (A,h) -> (r + sA, sh)
    LA = MM[s][VA] ^ r; LH = np.array([sidx[MM[s, h]] for h in S])[Hidx]
    Lq = LA * 60 + LH
    w = np.zeros((3, N), dtype=np.int64); g = np.arange(N)
    for i in range(4):
        w += C[:, g]; g = Lq[g]
    assert (g == np.arange(N)).all()        # q^4 = 1
    sh = LH                                   # index of s*h for each vertex
    w = (w + 2 * (Bt[t][:, Hidx] + Bt[t][:, sh])) % 4
    P = np.zeros(N, dtype=np.int64)
    for lay in layers:
        P[lay] = (P[par[lay]] + w[pj[lay], par[lay]]) % 4
    good_e = all(((P[RIGHT[j]] - P - w[j]) % 4 == 0).all() for j in range(3))
    good_o = ((P[Lq] - P) % 4 == 0).all()
    edges += 3 * N; ok_edges += good_e; ok_orbit += good_o
print("directed edges checked:", edges, " (paper: 180449280)")
print("q with a consistent potential:", ok_edges, "/", len(qs), "; with P(qg)=P(g):", ok_orbit, "/", len(qs))
# Theorem 1 scalar facts
g1 = root; gx0 = RIGHT[0, root]
print("c(1,0)+c(x0,0) odd (so R0 has order 16):", (C[0, g1] + C[0, gx0]) % 2 == 1)
# Y = R0^2 R1 started at (A,h): the scalar of its label over one traversal is c(g,0)+c(gx0,0)+c(gx0^2,1)
odd = all((C[0, g] + C[0, RIGHT[0, g]] + C[1, RIGHT[0, RIGHT[0, g]]]) % 2 == 1 for g in range(N))
print("every traversal of R0^2 R1 has odd scalar (so (R0^2R1)^3 has order 8):", odd)
