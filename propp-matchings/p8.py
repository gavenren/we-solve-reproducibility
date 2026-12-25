"""Problem 8: Aztec diamond of order n minus cells (0,0) and (-1,-2) (a knight's move apart, both
touching the centre region), with cells (i,j) for |i+1/2|+|j+1/2| <= n.  Reproduces Propp's table."""
import sys
from aztec import graph, factor
from pm import count
def diamond(n): return {(i, j) for i in range(-n-1, n+1) for j in range(-n-1, n+1) if abs(i+.5)+abs(j+.5) <= n}
for n in range(2, int(sys.argv[1]) + 1):
    t = count(*graph(diamond(n) - {(0, 0), (-1, -2)}))
    print(f'n={n}: {t} = {factor(t)}', flush=True)
