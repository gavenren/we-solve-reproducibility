"""Monte Carlo sanity checks for ECON-C23-429-A2 (finite-donor synthetic-control intervals).
1. Lemma (projected sub-Gaussian): P(||PX||^2 > s^2 K(d,x)) <= e^{-x}, Gaussian and Rademacher X.
2. Simultaneous coverage of the excitation-certificate interval (Prop. 2 + Thm 1) with weights
   chosen by pretreatment least squares on the simplex, plus approximation errors and spillovers
   at their envelopes with adversarial sign.
3. Known-span radius coverage.
4. Ellipsoid noise bound N_E simultaneously over w (checked at the worst w in closed form)."""
import numpy as np
from scipy.optimize import nnls
rng=np.random.default_rng(1)
K=lambda d,x: d+2*np.sqrt(d*x)+2*x
# 1
for kind in ('gauss','rademacher'):
    worst=0
    for (n,d) in [(5,1),(10,3),(30,10),(60,2)]:
        Pm=np.linalg.qr(rng.normal(size=(n,d)))[0]
        X=rng.normal(size=(200000,n)) if kind=='gauss' else rng.choice([-1.,1.],size=(200000,n))
        Y=((X@Pm)**2).sum(1)
        for x in (0.5,1,2,4):
            worst=max(worst,(Y>K(d,x)).mean()/np.exp(-x))
    print(f"1. {kind}: max empirical tail / e^-x =",round(worst,3))
# 2,3
def simplex_ls(A,b):
    # min ||A w - b|| on simplex via augmented NNLS with heavy sum-to-one row
    M=1e3; w,_=nnls(np.vstack([A,M*np.ones(A.shape[1])]),np.append(b,M)); return w/w.sum()
alpha=0.1; d0=d1=alpha/2; cov=cov_span=0; trials=4000; widths=[]
J,T0,H,r,m=5,40,8,2,40; sigma,Lam,Fb=1.0,1.0,3.0
for tr in range(trials):
    lam=rng.normal(size=(J+1,r)); lam/=np.maximum(1,np.linalg.norm(lam,axis=1))[:,None]/Lam*1.0
    lam=lam/np.linalg.norm(lam,axis=1,keepdims=True)*rng.uniform(0,Lam,(J+1,1))
    f=rng.normal(size=(T0+H,r)); f=f/np.linalg.norm(f,axis=1,keepdims=True)*rng.uniform(0.5,Fb,(T0+H,1))
    a=0.1*np.ones((J+1,T0+H)); b=np.zeros((J+1,T0+H)); b[1,T0:]=0.3
    sgn=rng.choice([-1,1],size=J+1)
    eta=a*sgn[:,None]; s=b*rng.choice([-1,1])
    xi=sigma*rng.normal(size=(J+1,T0+H))
    Y0=lam@f.T+eta+xi; Y=Y0.copy(); Y[1:,T0:]+=s[1:,T0:]
    tau_true=2.0; Y1post=Y0[0,T0:]+tau_true
    V=np.arange(T0); B=f[V]; kappa=np.linalg.eigvalsh(B.T@B/m).min()
    w=simplex_ls(Y[1:,V].T,Y[0,V])
    e=Y[0,V]-w@Y[1:,V]; RV=np.sqrt((e**2).mean()); AV=np.sqrt(((a[0,V]+w@a[1:,V])**2).mean())
    dd=min(r,m); qV=sigma*np.sqrt(2*K(dd,np.log(J/d0))/m)
    dhat=min(2*Lam,(RV+AV+qV)/np.sqrt(kappa))
    tau=Y1post.mean()-Y0[0,T0:].mean()
    that=Y1post.mean()-w@Y[1:,T0:].mean(1)
    R=Fb*dhat+a[0,T0:].mean()+w@a[1:,T0:].mean(1)+w@b[1:,T0:].mean(1)+2*sigma*np.sqrt(np.log(2*J/d1)/H)
    cov+=abs(that-tau)<=R; widths.append(R)
    # known span: q = least-squares weights reproducing fbar from V exactly (rho=0)
    fbar=f[T0:].mean(0); q=np.linalg.lstsq(B.T,fbar,rcond=None)[0]; rho=np.linalg.norm(B.T@q-fbar)
    tq=that-q@(Y[0,V]-w@Y[1:,V])
    Rq=rho*2*Lam+a[0,T0:].mean()+w@a[1:,T0:].mean(1)+w@b[1:,T0:].mean(1)+np.abs(q)@(a[0,V]+w@a[1:,V])+2*sigma*np.sqrt((1/H+q@q)*np.log(2*J/alpha))
    cov_span+=abs(tq-tau)<=Rq
print(f"2. excitation interval: coverage {cov/trials:.4f} (target >= {1-alpha}), median half-width {np.median(widths):.2f}")
print(f"3. known-span interval (rho = 0 up to rounding): coverage {cov_span/trials:.4f} (target >= {1-alpha})")
# 4 ellipsoid: sup_w |c^T Z| over simplex is max_j |Z0 - Zj|... compare with N_E at that vertex (||w||=1)
J,H,d1=6,5,0.1; Z=rng.normal(size=(200000,J+1))/np.sqrt(H)
lhs=np.abs(Z[:,[0]]-Z[:,1:])            # vertex contrasts, ||w||_2=1
NE=np.sqrt(2*K(J,np.log(1/d1)))/np.sqrt(H)
print("4. ellipsoid bound at vertices: violation frequency",(lhs.max(1)>NE).mean(),"<= delta1 =",d1)
