import numpy as np
from integral import T
for a in [2,3]:
    s=1/a; eps=np.logspace(-3,6,80); Ts=np.array([T(e,s) for e in eps]); d=np.diff(Ts)
    i=np.argmin(Ts); print(f"a={a}: min T={Ts[i]:.8f} at eps={eps[i]:.3e}; limit pi(1+1/a)={np.pi*(1+s):.8f}; increases at eps:",[f"{eps[j]:.2e}" for j in np.where(d>0)[0]][:10])
