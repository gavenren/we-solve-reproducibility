# Repaired Thomasse inequality on all tournaments with n <= N vertices (nauty gentourng), plus random oriented graphs.
import subprocess, sys, random
from collections import Counter
exec(open('check.py').read().split('N = int')[0])
N = int(sys.argv[1])
for n in range(2, N + 1):
    proc = subprocess.Popen(['nauty-gentourng', '-q', str(n)], stdout=subprocess.PIPE, text=True)
    tot = 0; hist = Counter(); viol = 0
    for s in proc.stdout:
        s = s.strip(); arcs = []; k = 0
        for i in range(n):
            for j in range(i + 1, n):
                arcs.append((i, j) if s[k] == '1' else (j, i)); k += 1
        v = slack(n, arcs); tot += 1; hist[min(v, 3)] += 1; viol += v < 0
    print(f"tournaments n={n}: {tot}; slack histogram (capped at 3) {dict(sorted(hist.items()))}; violations {viol}", flush=True)
random.seed(1); viol = 0; tot = 0; mins = Counter()
for n in range(8, 21):
    for _ in range(20000):
        pr = random.choice([0.1, 0.2, 0.3, 0.5, 0.8])
        arcs = []
        for i in range(n):
            for j in range(i + 1, n):
                if random.random() < pr: arcs.append((i, j) if random.random() < 0.5 else (j, i))
        v = slack(n, arcs); tot += 1; viol += v < 0; mins[n] = min(mins.get(n, 99), v)
print(f"random oriented graphs n=8..20: {tot}; violations {viol}; min slack per n {dict(mins)}")
