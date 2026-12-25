"""Problem 9: (2n)x(2n+1) Aztec rectangle minus its central square, versus Ciucu's Theorem 4.1
(formula (4.1) in Krattenthaler, math/9712204) with m=n, N=2n, all central vertices kept but t=n+1."""
from math import prod, factorial
from aztec import rect, graph, factor
from pm import count
for n in range(1, 6):
    c = set(rect(2*n, 2*n+1)); c.discard((0, 0)); t = count(*graph(c))
    m, N = n, 2*n
    ts = [x for x in range(1, N+2) if x != m+1]
    ev = [ts[2*i+1] for i in range(m)]; od = [ts[2*i] for i in range(m)]
    f = 2**(m*m+2*m) * prod(ev[j]-ev[i] for j in range(m) for i in range(j)) * prod(od[j]-od[i] for j in range(m) for i in range(j))
    f //= prod(factorial(i-1)**2 for i in range(1, m+1))
    print(f'n={n}: count={t} = {factor(t)}; Ciucu (4.1) = {f}; equal={t == f}')
