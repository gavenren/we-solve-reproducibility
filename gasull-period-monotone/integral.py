"""First integral: with v = 1/u = rho^{-N}, a = N/k = 1+2n/k, s = 1/a, the orbit through (theta=0, v0) satisfies
   w^{s+1} + ((1+s)/s) eps sin(phi) w^s = 1,   v = v0 w,  eps = 1/v0 = r^N,  phi = k theta,
and T(eps) = int_0^{2pi} w/(w + eps sin phi) dphi.  (Check: H = v^{s+1}/(s+1) + sin(phi) v^s/s is constant along du/dphi = a u^2 cos/(1+u sin).)
w(phi) is the unique positive root (the left side is increasing in w on the relevant branch); solved by bisection+Newton."""
import numpy as np
from scipy.integrate import solve_ivp
def w_of(phi,eps,s):
    c=(1+s)/s*eps*np.sin(phi)
    g=lambda w: w**(s+1)+c*w**s-1
    lo=max(0.0,-c)*(1+1e-15)+1e-300  # for c<0, g increasing for w > -c*s/(s+1); root is > -c
    lo=max(1e-300,-c); hi=max(1.0,1.0+abs(c))
    # g(lo)<=0 <= g(hi)
    for _ in range(200):
        m=0.5*(lo+hi)
        if g(m)>0: hi=m
        else: lo=m
    return 0.5*(lo+hi)
def T(eps,s,M=4000):
    ph=(np.arange(M)+0.5)*2*np.pi/M
    w=np.array([w_of(p,eps,s) for p in ph])
    return (w/(w+eps*np.sin(ph))).sum()*2*np.pi/M
if __name__=="__main__":
  # cross-check with direct ODE integration for (n,k)=(1,1) (a=3) at u0=2
  a=3; s=1/a
  def f(th,y):
      u=y[0]; den=1+u*np.sin(th); return [a*u*u*np.cos(th)/den, 1/den]
  sol=solve_ivp(f,[0,2*np.pi],[2.0,0.0],rtol=1e-12,atol=1e-14)
  print("ODE T(u0=2, a=3) =",sol.y[1,-1]," first-integral T =",T(2.0,s))
  for a in [1.2,1.5,5/3,2,3,5,7,9,21]:
      s=1/a; eps=np.logspace(-3,6,80); Ts=np.array([T(e,s) for e in eps])
      d=np.diff(Ts)
      print(f"a={a:.4f}: T(1e-3)={Ts[0]:.6f}  T(1e6)={Ts[-1]:.6e}  monotone decreasing on grid: {bool((d<0).all())}  max diff {d.max():.2e}",flush=True)
