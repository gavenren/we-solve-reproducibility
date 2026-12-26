"""Erdős #1131: numerics for Yi–Gill–Bu (arXiv:2612.04889).
I(x) = ∫_{-1}^{1} Σ_k ℓ_k(t)^2 dt for nodes x_1<...<x_n in [-1,1].  Σ ℓ_k^2 has degree 2n-2, so an
(n+1)-point Gauss–Legendre rule integrates it exactly.
 (1) I at the Gauss–Lobatto nodes of the weight (1-x^2)^{1/4} (±1 and the zeros of P^{(5/4,5/4)}_{n-2}),
     reported as n(2-I), against c* = Γ(1/4)^4/(16π^2) = 1.0942...
 (2) a numerical minimisation of I over all node sets (BFGS on an unconstrained parametrisation,
     started from (1)), to see that n(2 - min I) is at least as large and to test min I > 2 - 5/n.
"""
import numpy as np
from mpmath import mp, gamma, pi
from scipy.special import roots_jacobi, roots_legendre
from scipy.optimize import minimize
cstar=float(gamma(0.25)**4/(16*pi**2))
def I(x):
    # barycentric form: l_k(t) = (w_k/(t-x_k)) / sum_j w_j/(t-x_j)
    x=np.sort(np.asarray(x,float)); n=len(x); t,w=roots_legendre(n+2 if n%2==0 else n+3)
    D=x[:,None]-x[None,:]; np.fill_diagonal(D,1.0)
    lw=-np.log(np.abs(D)).sum(1); lw-=lw.max(); bw=np.exp(lw)*(-1.0)**np.arange(n)
    C=bw[:,None]/(t[None,:]-x[:,None]); L=C/C.sum(0)
    return float((L**2).sum(0)@w)
def gl_nodes(n,a=0.25):
    if n==2: return np.array([-1.,1.])
    r,_=roots_jacobi(n-2,a+1,a+1); return np.concatenate([[-1.],np.sort(r),[1.]])
print(f"c* = Gamma(1/4)^4/(16 pi^2) = {cstar:.6f}")
print(" n   n(2-I_GL)   n(2-min I)   min I > 2-5/n   (upper bound 2-2/(2n-1): n(2-.)= %s)"%"2n/(2n-1)")
for n in [3,4,5,6,7,8,9,10,12,15,16,20,24,32,40,48,64]:
    x0=gl_nodes(n); a=n*(2-I(x0))
    if n<=48:
        # optimise all n nodes in [-1,1] (L-BFGS-B), from the GL nodes and from Chebyshev-Lobatto nodes
        res=min((minimize(I, s0, method='L-BFGS-B', bounds=[(-1,1)]*n, options={'ftol':1e-15,'gtol':1e-11,'maxiter':5000})
                 for s0 in [x0, -np.cos(np.pi*np.arange(n)/(n-1))]), key=lambda r: r.fun)
        m=min(res.fun,I(x0)); b=n*(2-m); ok=m>2-5/n
        print(f"{n:3d}  {a:.6f}    {b:.6f}     {ok}")
    else:
        print(f"{n:3d}  {a:.6f}")
for n in [100,200,400,800]:
    print(f"{n:3d}  {n*(2-I(gl_nodes(n))):.6f}   (GL nodes only)")
