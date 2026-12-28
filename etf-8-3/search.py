"""Numerical search for a complex (8,3) ETF: minimise F(S) = ||G^2 - (8/3)G||_F^2, G = I + alpha S,
S Hermitian with zero diagonal and unimodular off-diagonal entries (phases theta_ij, i<j), alpha = sqrt(5/21).
F = 0 iff a (8,3) ETF exists (G is then the Gram matrix: G^2 = (N/M)G, rank 3, PSD since eigenvalues in {0, 8/3}).
Positive control: (7,3) (alpha^2 = 4/18 = 2/9) must reach F ~ 0 (difference-set ETF exists).
Also checks the record's identity F = 2 alpha^4 sum_{i<j} |sum_{k} S_ij S_jk S_ki - c|^2 on random S."""
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(0)
def build(th,N):
    S=np.zeros((N,N),complex); iu=np.triu_indices(N,1)
    S[iu]=np.exp(1j*th); S=S+S.conj().T; return S
def F(th,N,M):
    a=np.sqrt((N-M)/(M*(N-1))); S=build(th,N); G=np.eye(N)+a*S
    R=G@G-(N/M)*G; return np.sum(np.abs(R)**2)
# identity check
N=8; a=np.sqrt(5/21); c=2/(3*a)
for _ in range(3):
    th=rng.uniform(0,2*np.pi,28); S=build(th,8)
    T=S@S  # (S^2)_ij = sum_k S_ik S_kj
    rhs=2*a**4*sum(abs(S[i,j]*sum(S[j,k]*S[k,i] for k in range(8) if k not in (i,j))-c)**2 for i in range(8) for j in range(i+1,8))
    print("identity: F =",F(th,8,3)," RHS =",rhs)
for (N,M,runs) in ((7,3,50),(8,3,2000)):
    m=len(np.triu_indices(N,1)[0]); best=np.inf
    for r in range(runs):
        res=minimize(F,rng.uniform(0,2*np.pi,m),args=(N,M),method='BFGS',options=dict(gtol=1e-12,maxiter=3000))
        best=min(best,res.fun)
    print(f"(N,M)=({N},{M}): {runs} BFGS restarts, min F = {best:.3e}")
