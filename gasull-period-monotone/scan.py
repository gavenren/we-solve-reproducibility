"""dz/dt = i z + (z zbar)^n z^{k+1}.  Polar: rho' = rho^{N+1} cos(k th), th' = 1 + rho^N sin(k th), N = 2n+k.
u = rho^N:  du/dth = N u^2 cos(k th)/(1 + u sin(k th));  T(r) = int_0^{2pi} dth/(1+u sin(k th)), u(0)=r^N.
Scan T over u0 in the period annulus (orbit closes and th' > 0 throughout)."""
import numpy as np, mpmath as mp
from scipy.integrate import solve_ivp
def T_of(u0,n,k):
    N=2*n+k
    def f(th,y):
        u=y[0]; den=1+u*np.sin(k*th)
        return [N*u*u*np.cos(k*th)/den, 1/den]
    ev=lambda th,y: 1+y[0]*np.sin(k*th)-1e-9; ev.terminal=True
    s=solve_ivp(f,[0,2*np.pi],[u0,0.0],rtol=1e-12,atol=1e-14,events=ev)
    if s.status!=0 or abs(s.y[0,-1]-u0)>1e-7*max(1,u0): return None
    return s.y[1,-1]
for n in (1,2,3):
    for k in (1,2,3,4):
        us=np.linspace(1e-3,3,300); Ts=[]
        for u in us:
            t=T_of(u,n,k)
            if t is None: break
            Ts.append(t)
        Ts=np.array(Ts); d=np.diff(Ts)
        print(f"n={n} k={k}: annulus reached u0<= {us[len(Ts)-1]:.3f}; T from {Ts[0]:.6f} to {Ts[-1]:.6f}; max increment {d.max():.2e}; monotone decreasing: {bool((d<=1e-10).all())}",flush=True)
