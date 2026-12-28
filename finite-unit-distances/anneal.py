# Heuristic lower bounds (simulated annealing, swap moves) for max unordered unit pairs with |S| = p, p = 7..23.
# Only a LOWER bound for p >= 11; p = 7 is cross-checked against the exact value 9 from maxU.c.
import random, math
import numpy as np
random.seed(7)
for p in [7, 11, 13, 17, 19, 23]:
    n = p * p; pts = [(x, y) for x in range(p) for y in range(p)]
    A = np.array([[1 if ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) % p == 1 else 0 for b in pts] for a in pts], dtype=np.int32)
    best = 0; bestS = None
    for restart in range(30):
        S = random.sample(range(n), p); inS = np.zeros(n, bool); inS[S] = True
        deg = A[:, inS].sum(1)  # unit neighbours in S for every point
        cur = int(deg[inS].sum()) // 2; T = 2.0
        for it in range(20000):
            i = random.choice(S); j = random.randrange(n)
            if inS[j]: continue
            delta = int(deg[j] - A[j, i] - deg[i])
            if delta >= 0 or random.random() < math.exp(delta / T):
                S.remove(i); S.append(j); inS[i] = False; inS[j] = True
                deg += A[:, j] - A[:, i]; cur += delta
                if cur > best: best = cur; bestS = sorted(pts[k] for k in S)
            T = max(0.05, T * 0.9997)
    print(f"p={p:2d}: best found {best} unordered unit pairs (a full line with Q(v) a nonzero square gives {p}); set {bestS}", flush=True)
