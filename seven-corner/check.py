# Gowers seven-corner completions (AIM additive combinatorics Problem 2.9 record): brute-force checks of
# (1) S({0..N}) = [-floor(N/2), floor(3N/2)], N <= 40; (2) S(A) = A for Sidon A (all Sidon subsets of [0,11] and random);
# (3) C^x(A) <= n[E(A) - (2n^2 - n)] on all subsets of [0,11] plus random sets; equality cases; (4) powers of 3.
import itertools, random
def S_and_C(A):
    A = set(A); L = sorted(A); S = set(); C = 0
    for x in L:
        D = [y - x for y in L]
        for a in D:
            for b in D:
                if x + a + b not in A: continue
                for c in D:
                    if x + b + c in A and x + a + c in A:
                        S.add(x + a + b + c)
                        if a and b and c: C += 1
    return S, C
def energy(A):
    from collections import Counter
    r = Counter(u + v for u in A for v in A); return sum(k * k for k in r.values())
def sidon(A):
    s = [u + v for u, v in itertools.combinations_with_replacement(sorted(A), 2)]; return len(s) == len(set(s))
bad = 0
for N in range(0, 41):
    S, _ = S_and_C(range(N + 1)); bad += S != set(range(-(N // 2), 3 * N // 2 + 1))
print("interval formula N<=40 mismatches:", bad)
sid = bnd = tot = eq = 0; worst = 0
for m in range(0, 1 << 12):
    A = [i for i in range(12) if m >> i & 1]
    if not A: continue
    S, C = S_and_C(A); n = len(A); E = energy(A); tot += 1
    if not A or not set(A) <= S: bad += 1
    if sidon(A): sid += S != set(A)
    R = n * (E - (2 * n * n - n)); bnd += C > R
    if C == R and C > 0: eq += 1
    if R: worst = max(worst, C / R)
print(f"all {tot} nonempty subsets of [0,11]: A subset S(A) failures {bad}; Sidon with S != A: {sid}; C^x bound violations {bnd}; nontrivial equality cases {eq}; max C/R {worst:.4f}")
random.seed(1); sid = bnd = cnt = 0
for _ in range(3000):
    n = random.randint(2, 14); A = random.sample(range(random.randint(n, 60)), n)
    S, C = S_and_C(A); bnd += C > n * (energy(A) - (2 * n * n - n))
    if sidon(A): cnt += 1; sid += S != set(A)
print(f"3000 random sets: bound violations {bnd}; Sidon among them {cnt}, with S != A: {sid}")
for n in range(1, 9):
    A = [3 ** i for i in range(n)]; S, C = S_and_C(A)
    print(f"A_{n} = powers of 3: |S| = {len(S)}, S == A: {S == set(A)}, |A+A| = {len({u + v for u in A for v in A})}, n(n+1)/2 = {n * (n + 1) // 2}")
