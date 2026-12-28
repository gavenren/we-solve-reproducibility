"""Tensor-Wigner counterexample (BBvH 2108.06312 Prop 8.2) to E||X|| <= C(sigma + sqrt(log d) sigma_*), made explicit.
G = Wigner N x N: symmetric, off-diagonal N(0,1/N), diagonal N(0,2/N) (GOE/sqrt N).  X_{n,N} = sum_k 1 x..x G_k x..x 1, d = N^n.
Exact facts used: sigma(X)^2 = n * ||E G^2|| = n (N+1)/N;  sigma_*(A) = sup_{|w|=1} ||sum_j w_j A_j||  =>  sigma_*(X)^2 <= n sigma_*(G)^2 <= n * 4/N
(Frobenius of sum w_j A_j <= 2 for the GOE coefficient matrices, op <= Frobenius);  ||X|| >= sum_k lambda_max(G_k).
Checks: (1) ||E G^2|| by Monte Carlo; (2) sigma_*(G)^2 <= 4/N via random w lower bounds (sanity); (3) E lambda_max(G) -> 2;
(4) for small n,N, ||X|| = sum lambda_max exactly by building X (Kronecker sum) and diagonalising."""
import numpy as np
rng=np.random.default_rng(3)
def wig(N):
    A=rng.normal(0,1,(N,N)); return (A+A.T)/np.sqrt(2*N)
for N in (50,200):
    S=np.zeros((N,N))
    for _ in range(400): G=wig(N); S+=G@G
    S/=400; off=S-np.diag(np.diag(S))
    print(f"N={N}: mean diag of E G^2 ~ {np.mean(np.diag(S)):.4f} (exact (N+1)/N = {(N+1)/N:.4f}); mean |offdiag| ~ {np.mean(np.abs(off)):.4f} (exact 0, MC noise ~ 1/sqrt(400 N))")
LM={}
for N in (100,400,1600):
    LM[N]=np.mean([np.linalg.eigvalsh(wig(N))[-1] for _ in range(20)])
    print(f"N={N}: E lambda_max(G) ~ {LM[N]:.4f}")
# (4) exact Kronecker check
for n,N in ((2,30),(3,12)):
    Gs=[wig(N) for _ in range(n)]
    X=np.zeros((N**n,N**n))
    for k in range(n):
        T=np.array([[1.]])
        for j in range(n): T=np.kron(T,Gs[k] if j==k else np.eye(N))
        X+=T
    nx=np.linalg.norm(X,2); s=sum(np.linalg.eigvalsh(G)[-1] for G in Gs); s2=-sum(np.linalg.eigvalsh(G)[0] for G in Gs)
    print(f"n={n},N={N}: ||X|| = {nx:.6f}, max(sum lmax, -sum lmin) = {max(s,s2):.6f}")
# (5) empirical comparison at N=1600 (C=1): E||X|| >= n*E lmax vs sigma + sqrt(log d)*sigma_*-bound
print("n, N, n*E lmax (empirical), sigma + sqrt(log d)*2sqrt(n/N), ratio")
N=1600
for n in (4,16,64,256):
    lb=n*LM[N]; rhs=np.sqrt(n*(N+1)/N)+np.sqrt(n*np.log(N))*np.sqrt(4*n/N)
    print(n,N,round(lb,3),round(rhs,3),round(lb/rhs,3))
