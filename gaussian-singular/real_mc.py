"""Monte Carlo sanity check of the real half: alpha_R(d) = (1/d) E sum sigma_j(G), G_ij ~ N(0,1/d).
Reports estimates with standard errors for d = 1..D (numpy, batched SVD). Evidence only.
Usage: python3 real_mc.py D samples seed
"""
import sys, numpy as np
D, S, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = np.random.default_rng(seed)
prev = None
for d in range(1, D+1):
    vals = []
    left = S
    while left:
        b = min(left, 200000); left -= b
        G = rng.standard_normal((b, d, d)) / np.sqrt(d)
        vals.append(np.linalg.svd(G, compute_uv=False).mean(axis=1))
    v = np.concatenate(vals); m, se = v.mean(), v.std(ddof=1)/np.sqrt(S)
    extra = "" if prev is None else f"  diff vs d-1 = {m-prev[0]:+.5f} (se {np.hypot(se, prev[1]):.5f})"
    print(f"d={d:2d}: alpha_R = {m:.5f} +- {se:.5f}{extra}", flush=True)
    prev = (m, se)
print(f"d=1 exact sqrt(2/pi) = {np.sqrt(2/np.pi):.5f}; limit 8/(3pi) = {8/(3*np.pi):.5f}")
