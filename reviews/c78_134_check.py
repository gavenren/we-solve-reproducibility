"""Exhaustive check for ECON-C78-134-A1/A2: S_n and S_n^DP for n = 1, 2, 3 from the catalogue
definitions (stable matchings by brute force; behavioural primality by the product test on the
full reachable counter family; input primality by partitions into disjoint input blocks).
Reuses the analyser from c78_511_check.py.
"""
import itertools, importlib.util, sys, os
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'c78_511_check.py')).read().split("perms3 = list")[0]
ns = {}; exec(src, ns); analyse = ns['analyse']

def stable_count(PP, RR, n):
    rp = [{r: k for k, r in enumerate(PP[p])} for p in range(n)]
    rr = [{p: k for k, p in enumerate(RR[r])} for r in range(n)]
    c = 0
    for mu in itertools.permutations(range(n)):
        inv = {mu[p]: p for p in range(n)}
        if not any(rp[p][r] < rp[p][mu[p]] and rr[r][p] < rr[r][inv[r]] for p in range(n) for r in range(n)):
            c += 1
    return c

for n in (1, 2, 3):
    perms = list(itertools.permutations(range(n)))
    S = 0; SDP = 0; nDP = 0; witness = None
    for PP in itertools.product(perms, repeat=n):
        for RR in itertools.product(perms, repeat=n):
            k = stable_count(PP, RR, n); S = max(S, k)
            _, prime, conn, ip = analyse(PP, RR, n)
            if prime and ip:
                nDP += 1
                if k > SDP: SDP = k; witness = (PP, RR)
    print(f"n={n}: S_n={S}, S_n^DP={SDP}, doubly prime profiles={nDP}, a DP maximizer: {witness}")
