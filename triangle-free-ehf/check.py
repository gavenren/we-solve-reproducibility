# Triangle-free even-hole-free graphs, all graphs on <= N vertices (nauty geng -t = triangle-free):
# check 2-degeneracy, chi = ch = (1 edgeless / 2 forest with an edge / 3 contains a cycle), bipartite <=> forest.
# ch is not computed directly: 2-degenerate gives ch <= 3, forests are 2-choosable, and a cycle forces chi >= 3.
import sys, itertools, subprocess
sys.argv = [sys.argv[0], '0'] + sys.argv[1:]
src = open('/home/user/we-solve-reproducibility/even-hole-free/check.py').read().split('Nmax = int')[0]
exec(src)
N = int(sys.argv[2])
def tf_graphs(n):
    for s in subprocess.run(['nauty-geng', '-tq', str(n)], capture_output=True, text=True).stdout.split():
        data = [ord(c) - 63 for c in s]; M = data[0]; bits = []
        for x in data[1:]: bits += [(x >> (5 - i)) & 1 for i in range(6)]
        adj = [0]*M; k = 0
        for j in range(1, M):
            for i in range(j):
                if bits[k]: adj[i] |= 1 << j; adj[j] |= 1 << i
                k += 1
        yield M, adj
def degenerate2(n, adj):
    alive = (1 << n) - 1
    while alive:
        for v in range(n):
            if alive >> v & 1 and popcount(adj[v] & alive) <= 2: alive &= ~(1 << v); break
        else: return False
    return True
def is_forest(n, adj):
    e = sum(popcount(a) for a in adj) // 2
    seen = 0; comps = 0
    for s in range(n):
        if seen >> s & 1: continue
        comps += 1; st = [s]; seen |= 1 << s
        while st:
            v = st.pop(); nb = adj[v] & ~seen; seen |= nb
            while nb: b = nb & -nb; st.append(b.bit_length() - 1); nb ^= b
    return e == n - comps
tot = ehf = fails = 0; cnt = {1: 0, 2: 0, 3: 0}
for n in range(1, N + 1):
    for M, adj in tf_graphs(n):
        tot += 1
        if has_even_hole(M, adj): continue
        ehf += 1
        c = chi(M, adj); edges = any(adj); forest = is_forest(M, adj)
        want = 1 if not edges else (2 if forest else 3)
        bip = c <= 2
        if not degenerate2(M, adj) or c != want or bip != forest: fails += 1
        cnt[c] += 1
print(f"n <= {N}: {tot} triangle-free graphs, {ehf} even-hole-free; chi distribution {cnt}; failures {fails}")
# negative control: C6 (triangle-free, has an even hole) is bipartite but not a forest
C6 = [0]*6
for i in range(6): C6[i] |= 1 << ((i + 1) % 6) | 1 << ((i - 1) % 6)
print("control C6: even hole", has_even_hole(6, C6), "| bipartite", chi(6, C6) == 2, "| forest", is_forest(6, C6))
