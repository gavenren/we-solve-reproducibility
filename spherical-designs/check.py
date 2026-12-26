"""Numerical sanity check (not a proof): for t = 1..10, find N=(t+1)^2 distinct points on S^2
forming a spherical t-design, by trust-region least squares on the moment residuals
r_{l,m}(X) = sum_i Y_{l,m}(x_i), 1 <= l <= t (real orthonormal harmonics, (t+1)^2-1 equations).
Reports the max residual and the minimum pairwise distance (distinctness)."""
import numpy as np
from scipy.optimize import least_squares
from scipy.special import sph_harm_y
def resid(v,t):
    X=v.reshape(-1,3); X=X/np.linalg.norm(X,axis=1)[:,None]
    th=np.arccos(np.clip(X[:,2],-1,1)); ph=np.arctan2(X[:,1],X[:,0])
    out=[]
    for l in range(1,t+1):
        for m in range(-l,l+1):
            Y=sph_harm_y(l,abs(m),th,ph)
            y=np.sqrt(2)*(Y.real if m>0 else Y.imag) if m!=0 else Y.real
            out.append(y.sum())
    # keep points on the sphere
    out.extend(list(np.linalg.norm(v.reshape(-1,3),axis=1)-1))
    return np.array(out)
rng=np.random.default_rng(1)
for t in range(1,11):
    N=(t+1)**2; best=None
    for trial in range(20):
        # spiral start
        k=np.arange(N)+0.5; z=1-2*k/N; phi=np.pi*(1+5**0.5)*k
        X=np.c_[np.sqrt(1-z*z)*np.cos(phi),np.sqrt(1-z*z)*np.sin(phi),z]+0.05*rng.standard_normal((N,3))
        X/=np.linalg.norm(X,axis=1)[:,None]
        r=least_squares(resid,X.ravel(),args=(t,),method='trf',xtol=1e-15,ftol=1e-15,gtol=1e-15,max_nfev=5000)
        res=np.max(np.abs(resid(r.x,t)))
        Y=r.x.reshape(-1,3); Y/=np.linalg.norm(Y,axis=1)[:,None]
        D=np.linalg.norm(Y[:,None]-Y[None],axis=2)+10*np.eye(N); md=D.min()
        if best is None or res<best[0]: best=(res,md)
        if res<1e-12 and md>1e-3: break
    print(f"t={t:2d} N={N:3d} max moment residual={best[0]:.2e} min distance={best[1]:.4f}")
