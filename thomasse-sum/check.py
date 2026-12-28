# Thomasse (AIM 6.35), repaired form on simple oriented graphs: q(D) + S(D) >= m + p(D), where
# q = #ordered pairs at directed distance exactly 2, S = sum |d+ - d-|, m = #arcs, p = #{v: d+ > d-}.
# All oriented graphs on n vertices up to isomorphism (geng | directg -o -T); report minimum slack and violations.
import subprocess, sys
from collections import Counter
def slack(n, arcs):
    out = [0]*n; dp = [0]*n; dm = [0]*n
    for a, b in arcs: out[a] |= 1 << b; dp[a] += 1; dm[b] += 1
    q = 0
    for v in range(n):
        two = 0; x = out[v]
        while x:
            b = x & -x; two |= out[b.bit_length() - 1]; x ^= b
        two &= ~out[v] & ~(1 << v); q += bin(two).count('1')
    S = sum(abs(dp[v] - dm[v]) for v in range(n)); p = sum(dp[v] > dm[v] for v in range(n))
    return q + S - len(arcs) - p
N = int(sys.argv[1])
for n in range(1, N + 1):
    g = subprocess.run(['nauty-geng', '-q', str(n)], capture_output=True, text=True).stdout
    proc = subprocess.Popen(['nauty-directg', '-o', '-T', '-q'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    import threading
    threading.Thread(target=lambda: (proc.stdin.write(g), proc.stdin.close())).start()
    tot = 0; viol = []; hist = Counter()
    for line in proc.stdout:
        xs = list(map(int, line.split())); nn, m = xs[0], xs[1]
        arcs = [(xs[2 + 2 * i], xs[3 + 2 * i]) for i in range(m)]
        s = slack(nn, arcs); tot += 1; hist[min(s, 5)] += 1
        if s < 0 and len(viol) < 5: viol.append((s, arcs))
    print(f"n={n}: {tot} oriented graphs; slack histogram (capped at 5) {dict(sorted(hist.items()))}; violations shown {viol}", flush=True)
# sanity: transitive tournament on 5 has slack 0 (source's equality case); digon-free 3-cycle
TT = [(i, j) for i in range(5) for j in range(i + 1, 5)]
print("transitive tournament T5 slack:", slack(5, TT), "| directed C3 slack:", slack(3, [(0, 1), (1, 2), (2, 0)]))
