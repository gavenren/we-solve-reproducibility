"""Erdős #346: run the counterexample construction of 'A Counterexample to Erdős Problem 346'
(GPT Pro / Liam Price, 2026; Overleaf read link on erdosproblems.com/forum/thread/346/proof-claims).

a1..a4 = 1,2,3,5; a_{n+1} = S_{n-1} + b_n with 0 <= b_n <= a_n/4; b_n = p_n = (1-(-1)^n)/2
except at perturbation indices N_j, where b_{N_j} = floor(a_{N_j}/4).  N_j is the least index
> N_{j-1} such that (1) every tail a_m (m <= j) has a permanent interval certificate
[u,u+L] ⊆ Σ(a_m..a_N) with S_N - L - 1 <= (3/4) a_N, and (2) |a_N/a_{N-1} - φ| < 1/j and
|S_{N-1}/a_N - φ| < 1/j.  Subset-sum sets are exact big-integer bitsets.

Checks: the stages exist for j = 1..J; afterwards, on the prefix, (a) a_{n+1}/a_n >= 6/5;
(b) each certified interval for the tail at a_m really keeps growing to cover [u, u+L+S_n-S_N]
for all later n in the prefix (Lemma 'lock'); (c) Lemma 'infinite-delete': deleting any 3
terms i1<i2<i3 makes M = a_{i3+1}-1 unrepresentable (exhaustive on small indices);
(d) ratios at N_j and N_j+1 approach φ and φ+1/4."""
import sys
from fractions import Fraction as Fr
phi = (1 + 5**0.5) / 2
J = int(sys.argv[1]) if len(sys.argv) > 1 else 4

def sigma(terms):
    b = 1
    for t in terms: b |= b << t
    return b

def longest_run(b):
    # longest run of 1 bits in integer b: returns (u, L) with [u, u+L] all set
    best = (0, -1); s = bin(b)[2:][::-1]; i = 0; n = len(s)
    while i < n:
        if s[i] == '1':
            j = s.find('0', i)
            if j < 0: j = n
            if j - 1 - i > best[1]: best = (i, j - 1 - i)
            i = j
        else:
            i += 1
    return best

def p(n): return (1 - (-1)**n) // 2

a = [None, 1, 2, 3, 5]
b = {4: 0, 5: 1}
def S(n): return sum(a[1:n+1])
def extend_to(n):
    while len(a) - 1 < n:
        k = len(a) - 1          # define a_{k+1} = S_{k-1} + b_k
        if k not in b: b[k] = p(k)
        assert 0 <= b[k] <= Fr(a[k], 4)
        a.append(S(k-1) + b[k])

Ns, certs = [], {}
extend_to(6); assert a[5] == 6 and a[6] == 12
for j in range(1, J+1):
    N = max(6, (Ns[-1] + 1) if Ns else 6)
    while True:
        extend_to(N)   # hypothetical unperturbed continuation (b = p beyond last perturbation)
        ok = abs(a[N]/a[N-1] - phi) < 1/j and abs(S(N-1)/a[N] - phi) < 1/j
        cj = {}
        if ok:
            for m in range(1, j+1):
                u, L = longest_run(sigma(a[m:N+1]))
                if not (S(N) - L - 1 <= Fr(3, 4) * a[N]): ok = False; break
                cj[m] = (u, L, N)
        if ok: break
        N += 1
    assert N not in b or b[N] == p(N)
    b[N] = a[N] // 4          # perturbation; a_{N+1} not yet built
    del a[N+1:]               # discard the hypothetical tail beyond a_N
    Ns.append(N); certs.update({m: certs.get(m, cj[m]) for m in cj})
    print(f"stage {j}: N_j={N}, a_N={a[N]}, certificates for tails m<=j:",
          {m: cj[m][:2] for m in cj}, flush=True)

NMAX = Ns[-1] + 4
extend_to(NMAX)
print("prefix a_1..a_%d:" % NMAX, a[1:])
# (a)
assert all(Fr(a[n+1], a[n]) >= Fr(6, 5) for n in range(1, NMAX))
print("(a) a_{n+1}/a_n >= 6/5 on the prefix: OK; min ratio",
      min(Fr(a[n+1], a[n]) for n in range(1, NMAX)))
# (b)
for m, (u, L, N) in certs.items():
    for n in range(N, NMAX+1):
        bs = sigma(a[m:n+1]); hi = u + L + S(n) - S(N)
        mask = ((1 << (hi - u + 1)) - 1) << u
        assert bs & mask == mask, (m, n)
print("(b) every certified interval keeps extending as Lemma 'lock' says: OK for", len(certs), "tails")
# (c)
from itertools import combinations
cnt = 0
for i1, i2, i3 in combinations(range(1, 16), 3):
    keep = [a[n] for n in range(1, i3+2) if n not in (i1, i2, i3)]
    M = a[i3+1] - 1
    assert not (sigma([t for t in keep if t <= M]) >> M) & 1
    cnt += 1
print("(c) deleting 3 terms with indices < 16 leaves a_{i3+1}-1 unrepresentable: OK,", cnt, "cases")
# (d)
for N in Ns:
    print(f"(d) N={N}: a_N/a_(N-1) = {a[N]/a[N-1]:.5f}, a_(N+1)/a_N = {a[N+1]/a[N]:.5f}"
          f"  (φ = {phi:.5f}, φ+1/4 = {phi+0.25:.5f})")
