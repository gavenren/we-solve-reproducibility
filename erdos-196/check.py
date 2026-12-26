"""Executable rendering of the finite-extension construction in Kohlmeyer-Kruer,
'Erdos 196: a permutation of the natural numbers with no monotone four-term
arithmetic progression' (github.com/lkruer/conjectures, problems/erdos-196).

Builds admissible prefixes P_0 subset P_1 subset ... exactly as in Theorem 5.1,
except that the saturated set A is the *minimal* saturated superset of S u F
(any saturated superset works in the proof; the paper uses a weight-bounded one).
At every stage it asserts closure (4.1) and compatibility (4.2) of the new prefix,
and at the end checks by brute force that the prefix has no monotone 4-AP.
"""
import sys
from functools import cmp_to_key

def v2(x):
    return (x & -x).bit_length() - 1

def node(a, b):
    k = v2(abs(b - a)); return (k, a % (1 << k))

def bit(eta, x):
    k, r = eta; return ((x - r) >> k) & 1

def in_node(eta, x):
    k, r = eta; return x % (1 << k) == r

def build(steps):
    P = []; e0 = {}                      # e0: compatible assignment on R(P)
    for n in range(steps):
        S = set(P)
        if n in S: continue
        R = {node(a, b) for a in S for b in S if a != b}
        def e(eta):                      # adapted assignment (Section 4)
            if eta in R: return e0.get(eta, 0)
            olds = [x for x in S if in_node(eta, x)]
            if olds: return bit(eta, olds[0])   # unique child holding old entries
            return 0
        # minimal saturated superset of S u {n} at (R, e)
        A = set(S) | {n}; frontier = list(A)
        Rl = list(R)
        while frontier:
            y = frontier.pop()
            for eta in Rl:
                if in_node(eta, y) and bit(eta, y) != e(eta):
                    k, r = eta; pref = e(eta)
                    start = r + (pref << k); step = 1 << (k + 1)
                    for x in range(start, 2*y + 1, step):
                        if x not in A:
                            A.add(x); frontier.append(x)
        def cmp(a, b):
            eta = node(a, b); return -1 if bit(eta, a) == e(eta) else 1
        Bl = sorted(A - S, key=cmp_to_key(cmp))
        Q = P + Bl
        # new compatible assignment e+ (5.2) on R(Q)
        RQ = {node(a, b) for a in A for b in A if a != b}
        e0 = {eta: (e(eta) if eta in R else 1 - e(eta)) for eta in RQ}
        P = Q
        print('step',n,'len',len(P),'max',max(P),flush=True)
        check(P, e0)
    return P

def check(P, e0):
    pos = {x: i for i, x in enumerate(P)}; S = set(P)
    for i, a in enumerate(P):
        for j in range(i+1, len(P)):
            b = P[j]; c = 2*b - a
            if c < 0: continue
            d = 2*c - b
            if c in pos and pos[c] > j and d >= 0:
                assert d in pos and pos[d] < pos[c], ("closure fails", a, b, c, d)
            if c not in S and d >= 0 and d not in S:
                eta = node(a, b)
                assert e0.get(eta) == bit(eta, b), ("compatibility fails", a, b)

def monotone_4ap(P):
    pos = {x: i for i, x in enumerate(P)}
    for i, a in enumerate(P):
        for j in range(i+1, len(P)):
            b = P[j]; c = 2*b - a; d = 3*b - 2*a
            if c >= 0 and d >= 0 and c in pos and d in pos and j < pos[c] < pos[d]:
                return (a, b, c, d)
    return None

steps = int(sys.argv[1]) if len(sys.argv) > 1 else 13
P = build(steps)
print("prefix length", len(P), "contains 0..%d:" % (steps-1), set(range(steps)) <= set(P))
print("first 40 terms:", P[:40])
print("max value in prefix:", max(P))
bad = monotone_4ap(P)
print("monotone 4-AP in prefix:", bad)
print("ALL CHECKS PASSED" if bad is None else "FAIL")
