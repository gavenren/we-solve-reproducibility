# Oriented repair of the "distance to a good vertex" conjecture (AIM/Sullivan list):
#   G* = {v : |N2+(v)| >= |N+(v)|} (N2+ = exact distance 2);  claim: d(v, G*) <= |N+(v)| for every v.
# Exhaustive over all oriented graphs on n <= N vertices (geng | directg -o). Also records the max of d(v,G*) - |N+(v)|,
# checks the record's two partial claims (out-degree <= 3; neighbourhood-sink hypothesis), and the pyramid example.
import subprocess, sys, threading
from collections import Counter
def analyse(n, arcs):
    out = [0]*n
    for a, b in arcs: out[a] |= 1 << b
    pc = lambda x: bin(x).count('1')
    good = 0
    for v in range(n):
        two = 0; x = out[v]
        while x:
            b = x & -x; two |= out[b.bit_length() - 1]; x ^= b
        two &= ~out[v] & ~(1 << v)
        if pc(two) >= pc(out[v]): good |= 1 << v
    # BFS distances to good set (reverse direction: distance from v to G*)
    res = []
    for v in range(n):
        dist = 0; frontier = 1 << v; seen = frontier
        while frontier and not (frontier & good):
            nxt = 0; f = frontier
            while f:
                b = f & -f; nxt |= out[b.bit_length() - 1]; f ^= b
            frontier = nxt & ~seen; seen |= nxt; dist += 1
        d = dist if frontier & good else None
        res.append((pc(out[v]), d))
    # neighbourhood-sink hypothesis: every nonempty G[N+(x)] has a vertex with no out-arc inside N+(x)
    sinkhyp = all(out[x] == 0 or any((out[y.bit_length() - 1] & out[x]) == 0 for y in [1 << i for i in range(n) if out[x] >> i & 1]) for x in range(n))
    return good, res, sinkhyp
N = int(sys.argv[1])
for n in range(1, N + 1):
    g = subprocess.run(['nauty-geng', '-q', str(n)], capture_output=True, text=True).stdout
    proc = subprocess.Popen(['nauty-directg', '-o', '-T', '-q'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    threading.Thread(target=lambda: (proc.stdin.write(g), proc.stdin.close())).start()
    tot = 0; viol = []; worst = Counter(); empty_good = 0; sink_graphs = 0
    for line in proc.stdout:
        xs = list(map(int, line.split())); nn, m = xs[0], xs[1]
        arcs = [(xs[2 + 2 * i], xs[3 + 2 * i]) for i in range(m)]
        good, res, sh = analyse(nn, arcs); tot += 1; sink_graphs += sh
        if not good: empty_good += 1
        w = max(-99 if d is None else d - k for k, d in res)  # None would be a violation (unreachable)
        if any(d is None or d > k for k, d in res):
            if len(viol) < 3: viol.append(arcs)
            w = 99
        worst[w] += 1
    print(f"n={n}: {tot} oriented graphs ({sink_graphs} satisfy the neighbourhood-sink hypothesis); graphs with G* empty {empty_good}; "
          f"violations {sum(v for k, v in worst.items() if k > 0)}; histogram of max_v (d(v,G*) - |N+(v)|): {dict(sorted(worst.items()))}; examples {viol}", flush=True)
# pyramid with rows of sizes 1..m, all arcs R_i -> R_{i-1}
for m in range(2, 7):
    rows = []; c = 0
    for i in range(1, m + 1): rows.append(list(range(c, c + i))); c += i
    arcs = [(a, b) for i in range(1, m) for a in rows[i] for b in rows[i - 1]]
    good, res, _ = analyse(c, arcs)
    print(f"pyramid m={m}: good set {[v for v in range(c) if good >> v & 1]} (apex 0); (outdeg, distance) per row:",
          [res[rows[i][0]] for i in range(m)])
