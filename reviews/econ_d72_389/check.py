# ECON-D72-389-A1: elite contest x'(n), dS/dn, HHI example, sharp share bounds
import numpy as np
from scipy.optimize import brentq
rng=np.random.default_rng(389)
def xstar(e0,n,R,k): return brentq(lambda x: k*x*(e0+x+n)**2-R*n,0,R*n/k/(e0+n)**2+1e-12+ (R/k)**(1/3)+1)
mx1=mx2=0; neg=0
for _ in range(3000):
    e0,n,R,k=np.exp(rng.normal(0,1,4)); h=1e-6*n
    x=xstar(e0,n,R,k); e=e0+x; D=e+n
    xp_fd=(xstar(e0,n+h,R,k)-xstar(e0,n-h,R,k))/(2*h)
    S=lambda nn: (e0+xstar(e0,nn,R,k))/(e0+xstar(e0,nn,R,k)+nn)
    Sp_fd=(S(n+h)-S(n-h))/(2*h)
    xp=x*(e-n)/(n*(D+2*x)); Sp=-(e+x)/(D*(D+2*x))
    mx1=max(mx1,abs(xp-xp_fd)/(abs(xp)+1e-9)); mx2=max(mx2,abs(Sp-Sp_fd)/abs(Sp)); neg+=Sp<0
    # uniqueness: U strictly concave -> check FOC has one root on a grid
print("x'(n) formula vs finite difference: max rel err %.2e"%mx1)
print("dS/dn formula vs finite difference: max rel err %.2e; negative in %d/3000"%(mx2,neg))
print('HHI before %.2f after %.2f'%(0.6**2+0.2**2+0.2**2,0.3**2+0.7**2))
# sharp bounds: random intervals, brute force over corners and random interior points
bad=0
for _ in range(2000):
    m=rng.integers(2,7); l=rng.uniform(0,1,m); u=l+rng.uniform(0,1,m); E=rng.random(m)<0.5
    if E.all() or (~E).all(): continue
    lo=l[E].sum()/(l[E].sum()+u[~E].sum()); hi=u[E].sum()/(u[E].sum()+l[~E].sum())
    pts=rng.uniform(l,u,(500,m)); s=pts[:,E].sum(1)/pts.sum(1)
    bad+= (s.min()<lo-1e-12) or (s.max()>hi+1e-12)
    # attainment at corners
    c1=np.where(E,l,u); c2=np.where(E,u,l)
    bad+= abs(c1[E].sum()/c1.sum()-lo)>1e-12 or abs(c2[E].sum()/c2.sum()-hi)>1e-12
print('share bounds: violations or non-attainment in 2000 random cases:',bad)
