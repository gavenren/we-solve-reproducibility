# Random oriented graphs, n = 8..30, several densities: same test as check.py
import random
exec(open('check.py').read().split('N = int')[0])
random.seed(3); tot = viol = 0
for n in range(8, 31):
    for _ in range(4000):
        pr = random.choice([0.1, 0.2, 0.3, 0.5, 0.7, 0.9]); arcs = []
        for i in range(n):
            for j in range(i + 1, n):
                if random.random() < pr: arcs.append((i, j) if random.random() < 0.5 else (j, i))
        good, res, _ = analyse(n, arcs); tot += 1
        viol += any(d is None or d > k for k, d in res)
print(f"random oriented graphs n=8..30: {tot}; violations {viol}")
