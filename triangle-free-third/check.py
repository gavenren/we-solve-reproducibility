"""Exhaustive check: every triangle-free graph on n vertices with 3*delta >= n
is 4-colourable, and record the largest chromatic number found, for small n.
Graphs from nauty-geng -t (triangle-free) -d<ceil(n/3)> (min degree), connected not required."""
import subprocess, sys, networkx as nx
from itertools import product

def colourable(G, k):
    nodes = sorted(G, key=lambda v: -G.degree(v)); col = {}
    def bt(i):
        if i == len(nodes): return True
        v = nodes[i]; used = {col[u] for u in G[v] if u in col}
        for c in range(k):
            if c not in used:
                col[v] = c
                if bt(i + 1): return True
                del col[v]
            if c >= max(col.values(), default=-1) + 1: break  # symmetry: first new colour only
        return False
    return bt(0)

def chi(G):
    k = 1
    while not colourable(G, k): k += 1
    return k

if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    for n in range(3, N + 1):
        d = -(-n // 3)
        out = subprocess.run(['nauty-geng', '-tq', f'-d{d}', str(n)], capture_output=True, text=True).stdout.split()
        best = 0; cnt = 0
        for g6 in out:
            G = nx.from_graph6_bytes(g6.encode()); cnt += 1
            c = chi(G); best = max(best, c)
            assert c <= 4, (n, g6)
        print(f'n={n:2d} min_deg>={d}: {cnt} triangle-free graphs, max chromatic number {best}', flush=True)
