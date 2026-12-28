# Charbit spectral short-cycle question, small cases: over all oriented graphs n <= NMAX, compute the maximum spectral
# radius (i) overall (k=2: rho >= n/2 would need a digon) and (ii) among triangle-free ones (k=3: rho >= n/3).
import subprocess, threading, sys, numpy as np
NMAX = int(sys.argv[1])
for n in range(2, NMAX + 1):
    g = subprocess.run(['nauty-geng', '-q', str(n)], capture_output=True, text=True).stdout
    p = subprocess.Popen(['nauty-directg', '-o', '-T', '-q'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    threading.Thread(target=lambda: (p.stdin.write(g), p.stdin.close())).start()
    best = best3 = 0.0; arg3 = None
    for line in p.stdout:
        xs = list(map(int, line.split())); m = xs[1]
        A = np.zeros((n, n))
        for i in range(m): A[xs[2 + 2*i], xs[3 + 2*i]] = 1
        r = max(abs(np.linalg.eigvals(A))) if m else 0.0
        best = max(best, r)
        if np.trace(A @ A @ A) < 0.5 and r > best3: best3 = r; arg3 = xs
    print(f"n={n}: max rho over oriented graphs {best:.4f} (n/2 = {n/2}); max rho over triangle-free oriented {best3:.4f} (n/3 = {n/3:.4f})", flush=True)
