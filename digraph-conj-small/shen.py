# Shen's arc-degree-sum question (record prb_e9b1ca61): simple digraphs (digons allowed), delta+ >= 1,
# d+(u) + d+(v) >= 2r on every arc  =>  girth <= ceil(n/r)?  Exhaustive over all digraphs n <= NMAX (geng | directg).
import subprocess, threading, sys
NMAX = int(sys.argv[1])
def girth(n, out):
    best = 10**9
    for s in range(n):
        dist = {s: 0}; frontier = [s]; d = 0
        while frontier and d + 1 < best:
            d += 1; nf = []
            for v in frontier:
                for w in out[v]:
                    if w == s: best = min(best, d)
                    elif w not in dist: dist[w] = d; nf.append(w)
            frontier = nf
    return best
for n in range(2, NMAX + 1):
    g = subprocess.run(['nauty-geng', '-q', str(n)], capture_output=True, text=True).stdout
    p = subprocess.Popen(['nauty-directg', '-T', '-q'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    threading.Thread(target=lambda: (p.stdin.write(g), p.stdin.close())).start()
    tot = tested = bad = 0; ex = None
    for line in p.stdout:
        xs = list(map(int, line.split())); m = xs[1]; tot += 1
        out = [[] for _ in range(n)]
        for i in range(m): out[xs[2 + 2*i]].append(xs[3 + 2*i])
        if min(len(o) for o in out) < 1: continue
        tested += 1
        r = min(len(out[u]) + len(out[v]) for u in range(n) for v in out[u]) // 2
        if r < 1: continue
        gg = girth(n, out)
        if gg > -(-n // r): bad += 1; ex = ex or (out, r, gg)
    print(f"n={n}: digraphs {tot}, with delta+>=1 {tested}, counterexamples {bad} {ex if ex else ''}", flush=True)
