import numpy as np, sys
from liouville import solve
N=int(sys.argv[1])
for a in [0.3,0.4,0.5,0.55,0.6,0.65,0.68,0.7071067811865476,0.73,0.76,0.8,0.866,0.9165]:
    fp,_=solve(a,N); print(f"a={a:.4f} b={np.sqrt(1-a*a):.4f}: f'(0) ~ {fp:.6f}",flush=True)
