"""Independent check of the 'reflected layers' construction for distinct subset sums
(plby/lean-proofs, pdf/Erdos1b.pdf), cited on erdosproblems.com/1.

For parameters K>=2, s>=1 build the graph of Section 2, M = 2I - E, q = det M,
labels c = adj(M) e_a, then (Lemma 1.2) the padded integer set A.
Checks:
  1. q is positive and odd, and q/2^r = (P^{2s})_{00}/2 (eq. 3.2), exactly.
  2. Prop 3.1: q/2^r <= 1/(K+1) + K/(6(s+1)).
  3. For small r: equal-cardinality subset sums of the labels are distinct mod q.
  4. For small n: the padded set A is sum-distinct (all 2^n subset sums distinct).
  5. max A / 2^n, exactly, compared with Bohman's 0.22002 and with 3/(2K).
"""
import sys
from fractions import Fraction
from itertools import combinations
import numpy as np
import sympy as sp

def build(K, s):
    w, L = K-1, 2*s
    r = L*w + 1
    a, d = 0, L*w
    E = sp.zeros(r, r)
    for h in range(L):
        for j in range(w):
            v = h*w + j
            E[v, v+1] += 1
            E[v, (h+1)*w + (w-j) if h < L-1 else a] += 1
    E[d, a] += 1
    M = 2*sp.eye(r) - E
    q = int(M.det(method='bareiss'))
    c = M.adjugate()[:, a]
    labels = [int(x) % q for x in c]
    return r, q, labels

def P_matrix(K):
    P = [[Fraction(0)]*K for _ in range(K)]
    for i in range(K):
        P[i][0] = Fraction(1, 2**(K-1-i))
        for j in range(1, K-i):
            P[i][j] = Fraction(1, 2**(K-i-j))
    return P

def matpow00(P, n):
    K = len(P)
    v = [Fraction(0)]*K; v[0] = Fraction(1)
    for _ in range(n):
        v = [sum(v[i]*P[i][j] for i in range(K)) for j in range(K)]
    return v[0]

def eqcard_distinct(labels, q):
    r = len(labels)
    for k in range(1, r):
        seen = set()
        for S in combinations(labels, k):
            x = sum(S) % q
            if x in seen:
                return False
            seen.add(x)
    return True

def pad(labels, q, t):
    r = len(labels)
    b = (2**t + r)*q
    return [2**i*q for i in range(t)] + [b + c for c in labels]

def sum_distinct(A):
    sums = np.zeros(1, dtype=np.int64)
    for x in A:
        sums = np.concatenate([sums, sums + x])
    return np.unique(sums).size == sums.size

ok = True
print("K s  r   q   q/2^r   (P^2s)00/2  Prop3.1-bound  eq-card  padded n  sum-distinct  maxA/2^n")
for K, s in [(2,1),(2,2),(3,1),(3,2),(3,3),(4,1),(4,2),(5,1),(4,3),(6,1),(5,2)]:
    r, q, lab = build(K, s)
    ratio = Fraction(q, 2**r)
    rw = matpow00(P_matrix(K), 2*s)/2
    bound = Fraction(1, K+1) + Fraction(K, 6*(s+1))
    ok &= (q > 0 and q % 2 == 1 and ratio == rw and ratio <= bound)
    ec = eqcard_distinct(lab, q) if r <= 21 else None
    if ec is False: ok = False
    t = 2*int(np.ceil(np.log2(r)))
    A = pad(lab, q, t)
    n = len(A)
    sd = sum_distinct(A) if n <= 27 else None
    if sd is False: ok = False
    print(K, s, r, q, float(ratio), float(rw), float(bound), ec, n, sd, max(A)/2**n)
sys.stdout.flush()

print("\nLarger parameters (s = ceil(K^2/3), t = 2 ceil(log2 r)): exact maxA/2^n")
first = None
for K in range(2, 13):
    s = -(-K*K//3)
    r = 2*s*(K-1) + 1
    rw = matpow00(P_matrix(K), 2*s)/2
    q = int(rw*2**r)
    assert rw*2**r == q
    t = 2*int(np.ceil(np.log2(r)))
    n = r + t
    maxA = (2**t + r)*q + (q - 1)          # labels lie in [0, q)
    val = maxA / 2**n
    if first is None and val < 0.22002: first = (K, n)
    print(" K=%2d s=%2d r=%3d n=%3d  q/2^r=%.5f  3/(2K)=%.5f  maxA/2^n <= %.5f" % (K, s, r, n, float(rw), 1.5/K, val))
print("first K with maxA/2^n below Bohman's 0.22002:", first)
print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
