"""Check of ECON-C73-487-A1 (saturated scalar LQ game).
1. Riccati root, w(b)=rU, HJB residual of V on a fine grid for random parameters.
2. Independent best response: semi-Lagrangian value iteration for one player
   against the others' saturated feedback, compared with V (example N=2,a=r=U=1,q=5,M=2).
3. Trajectory-error bound delta|x0| t e^{-at} against RK4 simulation with random gains."""
import numpy as np
rng=np.random.default_rng(0)
def sat(z,U): return np.clip(z,-U,U)
def kroot(N,a,q,r): return (np.sqrt(a*a+(2*N-1)*q/r)-a)/(2*N-1)
def w(x,N,a,q,r,U):
    k=kroot(N,a,q,r); b=U/k; x=np.abs(x)
    return np.where(x<=b, r*k*x, (q*x*x+r*U*U)/(2*(a*x+N*U)))
# 1. HJB residual (min over u on a fine grid, compare with closed form)
worst=0
for _ in range(200):
    N=int(rng.integers(2,7)); a,q,r,U=rng.uniform(0.2,3,4); k=kroot(N,a,q,r); M=U/k*rng.uniform(1.1,4)
    assert abs((2*N-1)*r*k*k+2*r*a*k-q)<1e-10 and abs(w(U/k,N,a,q,r,U)-r*U)<1e-10
    xs=np.linspace(-M,M,401); us=np.linspace(-U,U,4001)
    Vp=np.sign(xs)*w(xs,N,a,q,r,U); s=sat(k*xs,U)
    H=0.5*(q*xs[:,None]**2+r*us[None,:]**2)+Vp[:,None]*(-a*xs[:,None]-(N-1)*s[:,None]+us[None,:])
    worst=max(worst,np.abs(H.min(1)).max()/(q*M*M+r*U*U))
    am=us[H.argmin(1)]; assert np.abs(am+s).max()<2*U/4000+1e-12
print("1. HJB relative residual max over 200 random games:",worst)
# 2. value iteration, example
N,a,q,r,U,M=2,1.,5.,1.,1.,2.; k=kroot(N,a,q,r); print("   k =",k)
xs=np.linspace(-M,M,801); us=np.linspace(-U,U,81); dt=0.004
V=np.zeros_like(xs)
f=-a*xs[:,None]-(N-1)*sat(k*xs,U)[:,None]+us[None,:]
xn=np.clip(xs[:,None]+dt*f,-M,M); c=0.5*(q*xs[:,None]**2+r*us[None,:]**2)*dt
for it in range(20000):
    Vn=(c+np.interp(xn,xs,V)).min(1)
    if np.abs(Vn-V).max()<1e-11: break
    V=Vn
Vex=np.array([np.trapezoid(w(np.linspace(0,abs(x),400),N,a,q,r,U),np.linspace(0,abs(x),400)) for x in xs])
print("2. value iteration iters",it,"; max |V_VI - V| =",np.abs(V-Vex).max(),"; max V =",Vex.max())
# 3. trajectory bound
def traj(gains,x0,T=12,h=1e-3):
    x=x0; out=[x]
    F=lambda x:-a*x-sum(sat(g*x,U) for g in gains)
    for _ in range(int(T/h)):
        k1=F(x);k2=F(x+h/2*k1);k3=F(x+h/2*k2);k4=F(x+h*k3);x=x+h/6*(k1+2*k2+2*k3+k4);out.append(x)
    return np.array(out)
ratio=0
for _ in range(200):
    gh=np.maximum(0,k+rng.normal(0,0.5,N)); x0=rng.uniform(-M,M)
    t=np.arange(int(12/1e-3)+1)*1e-3
    z=np.abs(traj(gh,x0)-traj([k]*N,x0)); delta=np.abs(gh-k).sum()
    bnd=delta*abs(x0)*t*np.exp(-a*t)
    ratio=max(ratio,(z[1:]/bnd[1:]).max())
print("3. max over 200 runs of simulated error / bound:",ratio)
