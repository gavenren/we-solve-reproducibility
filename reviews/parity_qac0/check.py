"""Exact/numerical checks of finite ingredients in Grier-Morris-Vasconcelos,
'How OpenAI proved Parity not in QAC0', arXiv 2612.13040, Sections 4-5 and Cor. 7.2.
1. Toffoli = reflection about a product state, eq. (4.6).
2. Lemma 5.1 (base case): ||Pi^M_{>=r} Pi^B_{=0} Pi^M_{=0}||^2 <= 2^{-r} for random product references.
3. Fact 5.6: explicit Chebyshev filter p(0)=1, |p(j)|<=eps on 1<=j<h, degree ~ sqrt(h) log(1/eps), K<h.
4. Lemma 5.7: binom(A,k) = sum_{|T|=k} Pi_T and sum |c_T| <= (K+1)(2N)^K, exact on small N.
5. Reflection-layer expansion (5.10): R Pi R = sum (-2)^{|I|+|J|} Pi^{B_I} Pi Pi^{B_J}.
6. Identity (7.5) for a random small circuit C, with D = C (H^{(x)n} (x) I) (Hadamards applied first).
"""
import numpy as np, itertools
from numpy.polynomial import chebyshev as Ch
from math import comb
rng = np.random.default_rng(7)
def rstate():
    v = rng.normal(size=2) + 1j*rng.normal(size=2); return v/np.linalg.norm(v)
def kron(*ms):
    out = np.array([[1.0+0j]])
    for m in ms: out = np.kron(out, m)
    return out
I2 = np.eye(2); X = np.array([[0,1],[1,0]]); H = np.array([[1,1],[1,-1]])/np.sqrt(2)
minus = np.array([1,-1])/np.sqrt(2)
# 1
for n in [1,2,3]:
    dim = 2**(n+1); Tof = np.eye(dim, dtype=complex)
    Tof[dim-2:, dim-2:] = X
    one = np.zeros(2**n); one[-1] = 1
    R = np.eye(dim) - 2*np.kron(np.outer(one, one), np.outer(minus, minus))
    assert np.allclose(Tof, R)
print("1. Toffoli = I - 2|1^n><1^n| (x) |-><-|  : OK for n=1,2,3")
# 2
def proj_count(refs, which):  # spectral projectors of mismatch count on all qubits
    n = len(refs); P = {}
    for pat in itertools.product([0,1], repeat=n):
        vecs = []
        for v, b in zip(refs, pat):
            vp = np.array([-np.conj(v[1]), np.conj(v[0])])
            vecs.append(vp if b else v)
        psi = kron(*[x.reshape(2,1) for x in vecs]).ravel()
        k = sum(pat); P[k] = P.get(k, 0) + np.outer(psi, psi.conj())
    return P
worst = 0
for trial in range(200):
    n = rng.integers(2, 7)
    w = [rstate() for _ in range(n)]; v = [rstate() for _ in range(n)]
    if trial % 4 == 0: v = [x if rng.random()<.5 else np.array([-np.conj(x[1]), np.conj(x[0])])*0.6+x*0.8 for x in w]; v=[x/np.linalg.norm(x) for x in v]
    PM = proj_count(w, 0); PB = proj_count(v, 0)
    for r in range(1, n+1):
        Ge = sum(PM[k] for k in PM if k >= r)
        nrm = np.linalg.norm(Ge @ PB[0] @ PM[0], 2)**2
        worst = max(worst, nrm * 2**r)
print(f"2. Lemma 5.1: max ||.||^2 * 2^r over 200 random families (n<=6) = {worst:.4f} (<= 1 expected)")
# 3
def filt(h, eps):
    K = 1
    while True:
        y0 = h/(h-2) if h > 2 else 3.0
        c = np.zeros(K+1); c[-1] = 1
        val = 1/Ch.chebval(y0, c)
        if abs(val) <= eps: break
        K += 1
    # p(x) = T_K((h-2x)/(h-2)) / T_K(h/(h-2))
    p = lambda x: Ch.chebval((h-2*np.asarray(x, float))/(h-2), c) * val
    return K, p
for h, eps in [(10, 1/3), (100, 1e-3), (1000, 1e-6), (10000, 1e-9)]:
    K, p = filt(h, eps)
    js = np.arange(1, h)
    print(f"3. h={h:5d} eps={eps:.0e}: K={K:4d} (<h: {K<h}), p(0)={p(0):.3f}, max|p(j)|,1<=j<h = {np.abs(p(js)).max():.2e}, "
          f"K/sqrt(h log(1/eps)) = {K/np.sqrt(h*np.log(1/eps)):.3f}")
# 4
for N in [3,4,5,6]:
    v = [rstate() for _ in range(N)]
    Pis = []
    for i in range(N):
        vp = np.array([-np.conj(v[i][1]), np.conj(v[i][0])])
        Pis.append(kron(*[np.outer(vp, vp.conj()) if j == i else I2 for j in range(N)]))
    A = sum(Pis)
    for k in range(N+1):
        lhs = np.eye(2**N, dtype=complex)
        for m in range(k): lhs = lhs @ (A - m*np.eye(2**N)) / (m+1)
        rhs = sum((np.linalg.multi_dot([np.eye(2**N)] + [Pis[i] for i in T]) if T else np.eye(2**N)) for T in itertools.combinations(range(N), k))
        assert np.allclose(lhs, rhs)
    # bound on coefficients for random p with |p(j)|<=1 on 0..K
    for K in range(N+1):
        pj = rng.uniform(-1, 1, K+1)
        a = [sum((-1)**(k-j)*comb(k, j)*pj[j] for j in range(k+1)) for k in range(K+1)]
        tot = sum(abs(a[k])*comb(N, k) for k in range(K+1))
        assert tot <= (K+1)*(2*N)**K + 1e-9 and all(abs(a[k]) <= 2**k + 1e-12 for k in range(K+1))
print("4. Lemma 5.7: binom(A,k) = sum_{|T|=k} Pi_T exact for N<=6; coefficient bounds hold")
# 5
n = 5
v = [rstate() for _ in range(n)]
PA = kron(*[np.outer(x, x.conj()) for x in [v[0], v[1]]], I2, I2, I2)  # support {0,1}
# layer: reflections on {0,2},{1,3},{4}
def prodproj(qs, refs):
    ms = [I2]*n
    for q, r in zip(qs, refs): ms[q] = np.outer(r, r.conj())
    return kron(*ms)
Bs = [prodproj([0,2],[rstate(),rstate()]), prodproj([1,3],[rstate(),rstate()]), prodproj([4],[rstate()])]
R = np.eye(2**n) 
for B in Bs: R = R @ (np.eye(2**n) - 2*B)
lhs = R @ PA @ R
rhs = 0
for I in itertools.product([0,1], repeat=2):
    for J in itertools.product([0,1], repeat=2):
        BI = np.eye(2**n); BJ = np.eye(2**n)
        for t in range(2):
            if I[t]: BI = BI @ Bs[t]
            if J[t]: BJ = BJ @ Bs[t]
        rhs = rhs + (-2)**(sum(I)+sum(J)) * BI @ PA @ BJ
print("5. (5.10) expansion with the non-intersecting reflection cancelled:", np.allclose(lhs, rhs))
# 6
n, a = 3, 2; N = n+a; dim = 2**N
def rand_layer():
    U = kron(*[np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0] for _ in range(N)])
    q = rng.permutation(N)[:3]; B = prodproj(sorted(q), [rstate() for _ in q][:3]) if False else None
    refs = [rstate() for _ in range(3)]
    ms = [I2]*N
    for qq, r in zip(q, refs): ms[qq] = np.outer(r, r.conj())
    return (np.eye(dim) - 2*kron(*ms)) @ U
C = rand_layer() @ rand_layer() @ rand_layer()
out = 0  # output qubit = qubit 0 (an input qubit, to expose operator order)
P = kron(*([np.outer([1,0],[1,0])] + [I2]*(N-1)))
Hn = kron(*([H]*n + [I2]*a))
def idx(bits): return int(''.join(map(str, bits)), 2)
for name, D in [("D = C Hn (H first)", C @ Hn), ("D = Hn C (H last)", Hn @ C)]:
    err = 0
    for S in itertools.chain.from_iterable(itertools.combinations(range(n), k) for k in range(1, n+1)):
        oneS = [1 if i in S else 0 for i in range(n)]
        lhs = sum((-1)**sum(x[i] for i in S) * 2/2**n * (C.conj().T @ P @ C)[idx(list(x)+[0]*a), idx(list(x)+[0]*a)]
                  for x in itertools.product([0,1], repeat=n))
        M = D.conj().T @ P @ D
        rhs = sum(2/2**n * M[idx([y[i]^oneS[i] for i in range(n)]+[0]*a), idx(list(y)+[0]*a)] for y in itertools.product([0,1], repeat=n))
        err = max(err, abs(lhs-rhs))
    print(f"6. identity (7.5) with {name}: max error {err:.2e}")
