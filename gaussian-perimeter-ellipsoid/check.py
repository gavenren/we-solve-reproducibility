"""Gaussian perimeter of ellipsoids E = a + B(unit ball), B = diag(b) (WLOG by rotation invariance of the Gaussian):
P(E) = int_{S^{n-1}} phi_n(a + B u) det(B) |B^{-1} u| dsigma(u).
n=2: exact 1D quadrature; n=3: 2D quadrature (scipy dblquad).
(1) limits E_{s,R}: P -> 2 phi_1(s) as R -> inf, -> sqrt(2/pi) as s -> 0;
(2) random search + Nelder-Mead over (b, a) for n=2,3: maximum stays below sqrt(2/pi) = 0.79788 (Kane's bound d/sqrt(2 pi), d=2)."""
import numpy as np
from scipy.integrate import quad, dblquad
from scipy.optimize import minimize
rng=np.random.default_rng(5)
K=np.sqrt(2/np.pi)
def P2(b,a):
    b=np.abs(b)+1e-12
    def f(t):
        u=np.array([np.cos(t),np.sin(t)]); x=a+b*u
        return np.exp(-x@x/2)/(2*np.pi)*b[0]*b[1]*np.linalg.norm(u/b)
    return quad(f,0,2*np.pi,limit=400,points=[np.pi/2,np.pi,3*np.pi/2])[0]
def P3(b,a):
    b=np.abs(b)+1e-12
    def f(ph,th):
        u=np.array([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)]); x=a+b*u
        return np.exp(-x@x/2)/(2*np.pi)**1.5*np.prod(b)*np.linalg.norm(u/b)*np.sin(th)
    return dblquad(f,0,np.pi,0,2*np.pi,epsabs=1e-10,epsrel=1e-8)[0]
phi1=lambda s: np.exp(-s*s/2)/np.sqrt(2*np.pi)
print("sqrt(2/pi) =",K)
print("n=1 sanity: interval [-r,r] perimeter 2phi(r); r=0.01 ->",2*phi1(0.01))
for s in (0.5,0.1,0.01):
    for R in (10,100,1000):
        print(f"n=2 E_(s={s},R={R}): P={P2(np.array([s,R]),np.zeros(2)):.6f}   2phi1(s)={2*phi1(s):.6f}")
print(f"n=3 E_(0.01,50,50): P={P3(np.array([0.01,50,50]),np.zeros(3)):.6f}")
print("n=2 ball radius 1:",P2(np.array([1,1.]),np.zeros(2))," exact e^{-1/2}=",np.exp(-.5))
best={2:0,3:0}
for n,P,trials in ((2,P2,300),(3,P3,25)):
    for _ in range(trials):
        x0=np.concatenate([np.exp(rng.uniform(-3,3,n)),rng.normal(0,1,n)])
        if n==2:
            res=minimize(lambda v:-P(v[:n],v[n:]),x0,method='Nelder-Mead',options=dict(maxiter=400,xatol=1e-6,fatol=1e-9))
            val=-res.fun
        else:
            val=P(x0[:n],x0[n:])
        best[n]=max(best[n],val)
    print(f"n={n}: best found {best[n]:.9f}, minus sqrt(2/pi) = {best[n]-K:.2e} (double-precision quad; at the degenerate limit roundoff ~1e-9, see probe.py for 30-digit values)")
