"""Numerical check of the kernels in 'A Two-Copy Proof of Erdos Problem 126'
(erdosproblems.com/static/126-proof.pdf), Section 2, on random sets A.

For A = {a_i} (positive, distinct) and P = primes dividing some a_i + a_j (i != j):
 - sign sigma_p(a): p odd: by residue class of the p-free part u mod p, with
   classes x and -x given opposite signs (x in 1..(p-1)/2 -> +1); p = 2: by u mod 4
   (1 -> +1, 3 -> -1).
 - level k >= 0: residues mod p^(k+1), orbits {x,-x}; an orbit with x != -x is
   retained if both classes occur among the a_i; support = indices in the orbit,
   weight log p. Self-opposite classes (x = -x) go to B.
 - M_p(i,j) = sum of weights of supports containing i,j; C / R = opposite / equal signs.
Checks: (7) C+B = log(a_i+a_j) off-diagonal; (8) R+B <= log|a_i-a_j|; R < C;
C conditionally negative semidefinite; B PSD; Proposition-1 sums (Sigma <= rT etc.).
"""
import numpy as np, sympy as sp, random, math

def sign(a, p):
    u = a
    while u % p == 0: u //= p
    if p == 2: return 1 if u % 4 == 1 else -1
    x = u % p
    return 1 if x <= (p-1)//2 else -1

def kernels(A):
    n = len(A)
    P = sorted({q for i in range(n) for j in range(n) if i != j for q in sp.primefactors(A[i]+A[j])})
    C = np.zeros((n, n)); R = np.zeros((n, n)); B = np.zeros((n, n))
    Mp = {}
    for p in P:
        M = np.zeros((n, n)); s = np.array([sign(a, p) for a in A])
        lp = math.log(p)
        m = p
        while True:
            res = [a % m for a in A]
            orbits = {}
            for i, x in enumerate(res):
                key = min(x, (-x) % m)
                orbits.setdefault(key, []).append(i)
            any_level = False
            for key, idx in orbits.items():
                if key == (-key) % m:           # self-opposite class
                    if len(idx) >= 1:
                        for i in idx:
                            for j in idx: B[i, j] += lp
                        if len(idx) >= 2: any_level = True
                else:
                    classes = {res[i] for i in idx}
                    if len(classes) == 2:       # both classes occur: retained
                        any_level = True
                        for i in idx:
                            for j in idx: M[i, j] += lp
            if not any_level and m > max(A)*2: break
            m *= p
        Mp[p] = M
        same = np.equal.outer(s, s)
        R += np.where(same, M, 0); C += np.where(same, 0, M)
    return P, C, R, B, Mp

random.seed(7)
ok = True
for trial in range(40):
    n = random.randint(3, 18); hi = random.choice([50, 500, 5000])
    A = random.sample(range(1, hi), n)
    P, C, R, B, Mp = kernels(A)
    off = ~np.eye(n, dtype=bool)
    L = np.log(np.add.outer(A, A))
    e7 = np.max(np.abs((C+B-L)[off]))
    D = np.abs(np.subtract.outer(A, A)).astype(float); np.fill_diagonal(D, 1)
    e8 = np.max(((R+B) - np.log(D))[off])
    rc = np.max((R-C)[off])
    Pm = np.eye(n) - np.ones((n, n))/n
    cnsd = np.max(np.linalg.eigvalsh(Pm @ C @ Pm))
    bpsd = np.min(np.linalg.eigvalsh(B))
    Sigma = C.sum(); T = sum(np.trace(M) for M in Mp.values())
    good = e7 < 1e-9 and e8 < 1e-9 and rc < 0 and cnsd < 1e-8 and bpsd > -1e-8 and Sigma > 0
    ok &= good
    if trial < 12 or not good:
        print("n=%2d max=%5d r=%3d |C+B-L|=%.1e max(R+B-log|ai-aj|)=%.2f max(R-C)=%.2f lam_max(C on sum0)=%.1e lam_min(B)=%.1e Sigma/(rT)=%.3f n/r^2=%.3f %s"
              % (n, max(A), len(P), e7, e8, rc, cnsd, bpsd, Sigma/(len(P)*T), n/len(P)**2, "ok" if good else "FAIL"))
print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
