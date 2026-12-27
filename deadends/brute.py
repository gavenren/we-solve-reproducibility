"""Brute-force BFS in the lamplighter group Z2 wr Z, generators a (toggle lamp at cursor), t^{+-1} (move cursor).
Counts dead ends (no neighbour farther from identity) in balls B_R."""
import sys
from collections import deque
R = int(sys.argv[1])
start = (frozenset(), 0)
dist = {start: 0}
q = deque([start])
def nbrs(g):
    S, p = g
    yield (S ^ {p}, p)
    yield (S, p + 1)
    yield (S, p - 1)
while q:
    g = q.popleft()
    if dist[g] == R + 1: continue
    for h in nbrs(g):
        if h not in dist:
            dist[h] = dist[g] + 1
            q.append(h)
for r in range(1, R + 1):
    ball = [g for g, d in dist.items() if d <= r]
    de = sum(1 for g in ball if all(dist[h] <= dist[g] for h in nbrs(g)))
    print(r, len(ball), de, de / len(ball))
