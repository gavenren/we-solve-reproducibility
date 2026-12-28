# Thomasse induced directed 2-paths (record): (1) exact degree identity on all oriented graphs n <= 7;
# (2) max tau over all oriented graphs for n <= 7; (3) balanced iterated-C4 construction: recurrence vs brute count
# (n <= 40), and defect bounds 0 <= Delta(n) <= (n/5) ceil(log4 n) for n <= 5000, exactness at powers of 4.
import subprocess, threading, itertools, math
from fractions import Fraction as F
def triple_counts(n, arcs):
    A = set(arcs); tau = eta = theta = 0
    for t in itertools.combinations(range(n), 3):
        es = [(u, v) for u in t for v in t if (u, v) in A]
        if len(es) == 1: eta += 1
        elif len(es) == 2:
            (a, b), (c, d) = es
            if b == c or d == a: tau += 1   # directed path x->y->z
        elif len(es) == 3:
            outd = [sum(1 for (u, v) in es if u == x) for x in t]
            if sorted(outd) == [1, 1, 1]: theta += 1
    return tau, eta, theta
def identity_ok(n, arcs):
    tau, eta, theta = triple_counts(n, arcs)
    dp = [0]*n; dm = [0]*n
    for u, v in arcs: dp[u] += 1; dm[v] += 1
    lhs = F(tau) + F(eta, 3) + 2 * theta
    rhs = F(n**3, 12) - F(1, 6) * sum((dp[v] - dm[v])**2 + (F(n, 2) - dp[v])**2 + (F(n, 2) - dm[v])**2 for v in range(n))
    return lhs == rhs, tau
for n in range(1, 8):
    g = subprocess.run(['nauty-geng', '-q', str(n)], capture_output=True, text=True).stdout
    proc = subprocess.Popen(['nauty-directg', '-o', '-T', '-q'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    threading.Thread(target=lambda: (proc.stdin.write(g), proc.stdin.close())).start()
    tot = bad = 0; best = 0
    for line in proc.stdout:
        xs = list(map(int, line.split())); m = xs[1]
        arcs = [(xs[2 + 2 * i], xs[3 + 2 * i]) for i in range(m)]
        ok, tau = identity_ok(n, arcs); tot += 1; bad += not ok; best = max(best, tau)
    print(f"n={n}: {tot} oriented graphs; identity failures {bad}; max tau {best}; n^3/15 = {n**3/15:.2f}; (n^3-n)/15 = {(n**3-n)/15:.2f}", flush=True)
def parts(n): return [n // 4 + (1 if i < n % 4 else 0) for i in range(4)]
P = {0: 0, 1: 0}
def Prec(n):
    if n in P: return P[n]
    ns = parts(n)
    P[n] = sum(Prec(x) for x in ns) + sum(ns[i] * ns[(i + 1) % 4] * ns[(i + 2) % 4] for i in range(4))
    return P[n]
def build(n, off=0):
    if n <= 1: return []
    ns = parts(n); starts = [off + sum(ns[:i]) for i in range(4)]; arcs = []
    for i in range(4):
        j = (i + 1) % 4
        arcs += [(u, v) for u in range(starts[i], starts[i] + ns[i]) for v in range(starts[j], starts[j] + ns[j])]
        arcs += build(ns[i], starts[i])
    return arcs
bad = 0
for n in range(0, 41):
    arcs = build(n); tau = triple_counts(n, arcs)[0] if n >= 3 else 0
    bad += tau != Prec(n)
print("construction: brute-force tau vs recurrence P(n), n <= 40: mismatches", bad)
bad = 0; worst = 0
for n in range(1, 5001):
    D = F(n**3 - n, 15) - Prec(n)
    ub = F(n, 5) * math.ceil(math.log(n, 4) - 1e-12) if n > 1 else 0
    if D < 0 or D > ub: bad += 1
    if n > 1: worst = max(worst, float(D / (n * max(1, math.log(n, 4)))))
print("defect 0 <= Delta(n) <= (n/5) ceil(log4 n) for n <= 5000: violations", bad, "| max Delta/(n log4 n) =", round(worst, 4))
print("powers of 4 exact (n^3-n)/15:", [(4**k, F(4**(3*k) - 4**k, 15) == Prec(4**k)) for k in range(1, 7)])
