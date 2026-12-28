# Exhaustive tests on all oriented graphs (no digons) with n <= NMAX (nauty geng | directg -o), up to isomorphism:
#  C64 (AIM CH Conj 6.4): some v with |N2+(v)| + d+(v) >= 2 d-(v)
#  C66 (Conj 6.6, compromise): some v with |N2+(v)| >= d-(v)   [record prb_e951f63c; checked as stated there]
#  TNN (Thomasse non-neighbour, only on 3-free graphs): some v with d+(v) <= |Z(v)|
#  CSS (only 3-free): feedback arc set tau(D) <= k/2, k = number of non-adjacent pairs
import subprocess, threading, sys, itertools
NMAX = int(sys.argv[1])
def fas(n, arcs):
    # minimum feedback arc set = |E| - max acyclic subgraph; DP over vertex orderings (subset DP)
    out = [0] * n
    for u, v in arcs: out[u] |= 1 << v
    INF = 10**9; best = [INF] * (1 << n); best[0] = 0
    for m in range(1 << n):
        if best[m] == INF: continue
        for v in range(n):
            if not m >> v & 1:
                # place v after the vertices in m: arcs from v back into m are backward (deleted)
                c = best[m] + bin(out[v] & m).count('1')
                if c < best[m | 1 << v]: best[m | 1 << v] = c
    return best[(1 << n) - 1]
for n in range(2, NMAX + 1):
    g = subprocess.run(['nauty-geng', '-q', str(n)], capture_output=True, text=True).stdout
    p = subprocess.Popen(['nauty-directg', '-o', '-T', '-q'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    threading.Thread(target=lambda: (p.stdin.write(g), p.stdin.close())).start()
    tot = f64 = f66 = n3 = ftnn = fcss = 0; ex = {}
    for line in p.stdout:
        xs = list(map(int, line.split())); m = xs[1]; arcs = [(xs[2 + 2*i], xs[3 + 2*i]) for i in range(m)]
        tot += 1
        out = [set() for _ in range(n)]; inn = [set() for _ in range(n)]
        for u, v in arcs: out[u].add(v); inn[v].add(u)
        n2 = [set().union(*[out[u] for u in out[v]]) - out[v] - {v} if out[v] else set() for v in range(n)]
        if not any(len(n2[v]) + len(out[v]) >= 2 * len(inn[v]) for v in range(n)): f64 += 1; ex.setdefault('C64', arcs)
        if not any(len(n2[v]) >= len(inn[v]) for v in range(n)): f66 += 1; ex.setdefault('C66', arcs)
        tri = any(w in inn[u] for u, v in arcs for w in out[v])
        if not tri:
            n3 += 1
            Z = [n - 1 - len(out[v]) - len(inn[v]) for v in range(n)]
            if not any(len(out[v]) <= Z[v] for v in range(n)): ftnn += 1; ex.setdefault('TNN', arcs)
            k = n * (n - 1) // 2 - m
            if 2 * fas(n, arcs) > k: fcss += 1; ex.setdefault('CSS', arcs)
    print(f"n={n}: oriented graphs {tot}; C6.4 failures {f64}; C6.6 failures {f66}; 3-free {n3}: non-neighbour failures {ftnn}, CSS failures {fcss}; first examples {ex}", flush=True)
