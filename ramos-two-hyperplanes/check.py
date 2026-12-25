"""Numerical check of Frick's counterexample to the Ramos conjecture (arXiv:2609.26723, Lemma 4.1).
Builds the 4n-2 symmetric forms A_i on R^{2n} (complex polynomials of degree < n) and checks
(1) each A_i is positive definite, (2) phase retrieval: for every unit u the vectors A_1u..A_mu span R^{2n},
measured by the smallest singular value of [A_1u ... A_mu], minimised over the sphere (multistart + local opt)."""
import numpy as np
from scipy.optimize import minimize
def forms(n):
    r=2*n
    def cplx(v): return v[:n]+1j*v[n:]
    def mat(f):
        M=np.zeros((r,r)); E=np.eye(r)
        for i in range(r):
            for j in range(r): M[i,j]=f(cplx(E[i]),cplx(E[j]))
        assert np.allclose(M,M.T); return M
    c=lambda j: (lambda p,q: sum(p[a]*q[j-a] for a in range(n) if 0<=j-a<n))
    T=[]
    for j in range(2*n-1):
        if j!=1: T.append(mat(lambda p,q,j=j: c(j)(p,q).real))
        T.append(mat(lambda p,q,j=j: c(j)(p,q).imag))
    D=mat(lambda p,q: (np.sum(p*np.conj(q))).real+0.5*c(1)(p,q).real)
    return [D]+[D+0.25*t for t in T]
def smin(u,A):
    u=u/np.linalg.norm(u); M=np.column_stack([a@u for a in A])
    return np.linalg.svd(M,compute_uv=False)[-1]
rng=np.random.default_rng(0)
for n in (2,3,4):
    A=forms(n); r=2*n
    pd=min(np.linalg.eigvalsh(a)[0] for a in A)
    best=min((minimize(smin,rng.normal(size=r),args=(A,),method='Nelder-Mead',options={'xatol':1e-10,'fatol':1e-12,'maxiter':20000}).fun for _ in range(300)))
    print(f"n={n}: m={len(A)} forms on R^{r}; min eigenvalue over forms={pd:.4f} (bound 1/4); min over sphere of sigma_min[A_i u]={best:.4f}")
    print(f"   -> {len(A)} Gaussians in R^{len(A)+r-1}; Ramos predicts every {len(A)} masses equipartitionable in dim ceil(3m/2)={-(-3*len(A)//2)}")
