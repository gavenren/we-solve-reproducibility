import numpy as np
from liouville import solve
for a in [0.68,0.69,0.7,0.7071067811865476,0.7141428428542850,0.7242,0.7332]:
    fp,_=solve(a,160); print(f"N=160 a={a:.6f} b={np.sqrt(1-a*a):.6f}: f'(0) ~ {fp:.7f}",flush=True)
