"""Checks of the explicit lemmas in Howe–Huffman–Kohlmeyer–Kruer, 'Small maximal integer Sidon
sets by finite phase colorings' (hexagon:2611.00767v1).  The existential steps (covering
alphabets, periodic word) are not computable at realistic sizes and are not checked here."""
import random
from sympy import primerange
from itertools import combinations_with_replacement as cwr

def is_sidon(S):
    s = set()
    for a, b in cwr(sorted(S), 2):
        if a + b in s: return False
        s.add(a + b)
    return True

def c(p, t): return t + 2*p*((t*t) % p)

# Lemma 3.1 (seed): C_p Sidon, p elements, inside [0, 2p^2)
for p in primerange(3, 400):
    C = [c(p, t) for t in range(p)]
    assert len(set(C)) == p and max(C) < 2*p*p and is_sidon(C)
print("Lemma seed: C_p Sidon of size p in [0,2p^2) for all odd primes p < 400")

# Lemma 3.2 (exact lift) and the exact good-label criterion (both directions):
# for 1<=d<p, 1<=H<p, the integers d - p*s + 2pH - e*Q (s,e in {0,1}) that lie in D_p
# are exactly the one given by the lift's (sigma, eps).
cnt = 0
for p in primerange(3, 60):
    Q = 2*p*p; C = [c(p, t) for t in range(p)]
    D = {x - y for x in C for y in C}
    for d in range(1, p):
        inv = pow(2*d, -1, p)
        for H in range(1, p):
            t = ((H + d*d) * inv) % p
            sig = 1 if t < d else 0; u = t - d + p*sig; eps = 1 if (t*t) % p < H else 0
            assert 0 <= u < p and c(p, t) - c(p, u) == d - p*sig + 2*p*H - eps*Q
            good = [(s, e) for s in (0, 1) for e in (0, 1) if d - p*s + 2*p*H - e*Q in D]
            assert good == [(sig, eps)], (p, d, H, good)
            cnt += 1
print("Lemma lift + criterion (necessity and sufficiency): OK on", cnt, "triples (p<60)")

# Ruler: a_r(h) = 2rh + <h^2>_r is Sidon on [0,r), steps in (r,3r), and the carry identity
for r in primerange(3, 120):
    a = [2*r*h + (h*h) % r for h in range(r + 10)]
    assert is_sidon(a[:r]) and all(r < a[h+1] - a[h] < 3*r for h in range(r + 4))
    for h in range(r):
        for j in range(8):
            e = ((h*h) % r + 2*h*j + j*j) // r
            assert a[h+j] - a[h] == 2*(r+h)*j + j*j - r*e
print("Ruler: Sidon on [0,r), r < step < 3r, carry identity: OK for primes r < 120")

# Lemma 5.1 (union): random toy alphabets with K, T chosen so that the residues
# v = 4p+T+delta+2p*eps (mod K) have unique label pair sums and are sum-free.
random.seed(3); trials = 0
while trials < 300:
    b = random.randint(2, 4); M = random.randint(3, 25)
    delta = [random.randint(0, M) for _ in range(b)]; epsl = [random.randint(0, 1) for _ in range(b)]
    p = random.choice([7, 11, 13, 17, 19, 23]); r = random.choice([5, 7, 11, 13])
    K = random.randint(4*M + b**3 + 1, 8*M + b**3 + 40); T = random.randrange(K)
    v = [(4*p + T + delta[l] + 2*p*epsl[l]) % K for l in range(b)]
    ps = {}
    ok = True
    for i, j in cwr(range(b), 2):
        s = (v[i] + v[j]) % K
        if s in ps and ps[s] != (i, j): ok = False
        ps[s] = (i, j)
        if any((v[i] + v[j] - v[k]) % K == 0 for k in range(b)): ok = False
    if not ok: continue
    lab = [random.randrange(b) for _ in range(r)]
    a = [2*r*h + (h*h) % r for h in range(r)]
    A = [p*(K*a[h] + 4*p + T + delta[lab[h]] + 2*p*epsl[lab[h]]) for h in range(r)]
    S = [c(p, t) for t in range(p)] + A
    assert len(set(S)) == len(S) and is_sidon(S)
    trials += 1
print("Lemma union: Sidon for", trials, "random admissible toy alphabets and random labels")

# Proposition 1.2 (lower bound): greedy maximal Sidon sets in [1,N] have size >= (N/3)^(1/3)
for N in [50, 200, 1000, 3000]:
    for seed in range(5):
        rnd = random.Random(seed); order = list(range(1, N+1)); rnd.shuffle(order)
        A = []; sums = set()
        for x in order:
            new = [x + a for a in A] + [2*x]
            if len(set(new)) == len(new) and not (set(new) & sums):
                A.append(x); sums |= set(new)
        # maximality check
        assert all(not is_sidon(A + [x]) for x in range(1, N+1) if x not in A) if N <= 200 else True
        assert len(A) >= (N/3)**(1/3)
print("Prop lower bound: OK on random greedy maximal Sidon sets (maximality verified for N<=200)")
