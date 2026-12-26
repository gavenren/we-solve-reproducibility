"""Anisotropic thin-shell check: Var|X|^2 <= 8 Tr(Sigma^2) <= 8 lambda_max(Sigma) E|X|^2
for centred log-concave X (Monte Carlo, N=10^6 per case). Cases: A Z with Z = product of centred
exponentials / uniforms / Laplace, A random; random linear images of uniform points in polytopes."""
import numpy as np
from scipy.spatial import Delaunay
rng=np.random.default_rng(7); N=1_000_000
def stat(X):
  X=X-X.mean(0); S=np.atleast_2d(np.cov(X.T)); r=(X**2).sum(1)
  return r.var()/(8*np.trace(S@S)), r.var()/(np.linalg.eigvalsh(S)[-1]*r.mean())
gens={'exp':lambda n:rng.exponential(size=(N,n))-1,'unif':lambda n:rng.uniform(-1,1,(N,n)),'laplace':lambda n:rng.laplace(size=(N,n))}
worst=0
for name,g in gens.items():
  for n in [1,2,5,20]:
    for t in range(3):
      A=rng.normal(size=(n,n))@np.diag(np.exp(rng.normal(0,1.5,n)))
      a,b=stat(g(n)@A.T)
      if name=='exp':  # exact: Var(Z^T M Z) = (mu4-3) sum M_ii^2 + 2 tr M^2, mu4 = 9, M = A^T A; tr Sigma^2 = tr M^2
        M=A.T@A; ex=(6*np.sum(np.diag(M)**2)+2*np.trace(M@M))/(8*np.trace(M@M)); print(f"   exact Var/(8 tr S^2) for this A: {ex:.6f}"); a=ex
      worst=max(worst,a)
      print(f"{name:8s} n={n:2d}: Var/(8 tr S^2) = {a:.4f}   Var/(lambda_max E|X|^2) = {b:.4f}")
def unif_polytope(V,M):
  tri=Delaunay(V); S=tri.simplices; vol=np.abs(np.linalg.det(V[S[:,1:]]-V[S[:,:1]]))
  idx=rng.choice(len(S),M,p=vol/vol.sum()); w=rng.dirichlet(np.ones(V.shape[1]+1),M)
  return np.einsum('ni,nij->nj',w,V[S[idx]])
for n in [2,3,4]:
  for t in range(3):
    P=unif_polytope(rng.normal(size=(n+4,n)),N); A=rng.normal(size=(n,n))@np.diag(np.exp(rng.normal(0,1.5,n)))
    a,b=stat(P@A.T); worst=max(worst,a)
    print(f"polytope n={n}: Var/(8 tr S^2) = {a:.4f}   Var/(lambda_max E|X|^2) = {b:.4f}")
print("worst Var/(8 tr S^2) (exact for exp cases, Monte Carlo otherwise):",round(worst,4),"(<= 1 predicted; =1 only for products of exponentials up to rotation)")
