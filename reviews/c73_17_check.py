"""Checks for ECON-C73-17-A3: one-shot (first-stage-only) payoffs, |K|=2.
L(p): informed maxmin by LP; u(p): nonrevealing matrix value by LP; cav u by upper hull on a grid.
Checks the paper's example (u=p(1-p), L=min(p,1-p)), the universal bound L>=cav u, 1-Lipschitz
of L, u, cav u in l1, the coupling transport inequality, and Caratheodory support reduction."""
import numpy as np
from scipy.optimize import linprog
rng=np.random.default_rng(3)
def value(M):  # max_x min_j x^T M
    I,J=M.shape; c=np.r_[np.zeros(I),-1]
    A=np.c_[-M.T,np.ones(J)]; r=linprog(c,A_ub=A,b_ub=np.zeros(J),A_eq=np.r_[np.ones(I),0][None],b_eq=[1],bounds=[(0,None)]*I+[(None,None)],method='highs')
    return -r.fun
def Lval(As,p):  # variables x_k(i)*p_k = y_k(i) >=0, sum_i y_k(i)=p_k ; max t s.t. sum_k sum_i y_k(i)A^k_ij >= t
    K=len(As); I,J=As[0].shape; n=K*I
    c=np.r_[np.zeros(n),-1]
    A=np.c_[-np.hstack([Ak for Ak in As]).reshape(I*K,J).T if False else -np.concatenate([Ak for Ak in As],0).T,np.ones(J)]
    Aeq=np.zeros((K,n+1))
    for k in range(K): Aeq[k,k*I:(k+1)*I]=1
    r=linprog(c,A_ub=A,b_ub=np.zeros(J),A_eq=Aeq,b_eq=p,bounds=[(0,None)]*n+[(None,None)],method='highs')
    return -r.fun
def cav(grid,vals):
    # upper concave hull on grid of p in [0,1]
    out=np.empty_like(vals)
    for a,pa in enumerate(grid):
        best=vals[a]
        for i in range(a+1):
            for j in range(a,len(grid)):
                if j==i: continue
                w=(grid[j]-pa)/(grid[j]-grid[i]); best=max(best,w*vals[i]+(1-w)*vals[j])
        out[a]=best
    return out
grid=np.linspace(0,1,41)
A0=np.array([[1.,0],[0,0]]); A1=np.array([[0.,0],[0,1]])
u=np.array([value(p*A0+(1-p)*A1) for p in grid]); L=np.array([Lval([A0,A1],np.array([p,1-p])) for p in grid])
print("example: max|u-p(1-p)| =",abs(u-grid*(1-grid)).max()," max|L-min(p,1-p)| =",abs(L-np.minimum(grid,1-grid)).max(),
      " cav u = u:",abs(cav(grid,u)-u).max()<1e-9, " at p=1/2: L=",L[20]," cav u=",u[20])
bad=0;lip=0;eqcount=0
for t in range(60):
    I,J=rng.integers(1,4,2)
    As=[rng.uniform(0,1,(I,J)) for _ in range(2)]
    u=np.array([value(p*As[0]+(1-p)*As[1]) for p in grid]); L=np.array([Lval(As,np.array([p,1-p])) for p in grid]); c=cav(grid,u)
    bad+= (L<c-1e-8).sum(); eqcount+= np.allclose(L,c,atol=1e-8)
    for f in (u,L,c): lip=max(lip,(np.abs(np.diff(f))/(2*np.diff(grid))).max())
print(f"60 random one-shot games (|I|,|J|<=3): universal bound L>=cav u violated at {bad} grid points; L=cav u everywhere in {eqcount}; max l1-Lipschitz ratio of u,L,cav u = {lip:.4f} (claimed <=1)")
# coupling transport: random p,p', random splitting of p
worst=0
for t in range(2000):
    m=rng.integers(2,6); p=rng.dirichlet(np.ones(m)); pp=rng.dirichlet(np.ones(m))
    if rng.random()<.3: p[rng.integers(m)]=0; p/=p.sum()
    T=np.diag(np.minimum(p,pp)); rr=p-np.diag(T); cc=pp-np.diag(T); d=rr.sum()
    if d>1e-15: T=T+np.outer(rr,cc)/d
    S=np.where(p[:,None]>0,T/np.where(p[:,None]>0,p[:,None],1),np.eye(m))
    R=rng.integers(1,6); lam=rng.dirichlet(np.ones(R))
    Q=rng.dirichlet(np.ones(m),size=R); 
    # force barycenter p: Q_r = (p + noise) normalized -> adjust last split
    Q[-1]=(p-(lam[:-1,None]*Q[:-1]).sum(0))/lam[-1]
    if (Q[-1]<0).any(): continue
    Qp=Q@S
    assert np.allclose(lam@Qp,pp,atol=1e-10) and np.allclose(T.sum(1),p) and np.allclose(T.sum(0),pp)
    worst=max(worst,(lam*np.abs(Qp-Q).sum(1)).sum()-np.abs(p-pp).sum())
print(f"coupling transport: max of sum_r lam_r|q'_r-q_r|_1 - |p-p'|_1 = {worst:.2e} (claimed <= 0)")
# Caratheodory reduction
worst=0
for t in range(500):
    m=rng.integers(2,5); R=rng.integers(m+1,m+6); lam=rng.dirichlet(np.ones(R)); Q=rng.dirichlet(np.ones(m),size=R); a=rng.uniform(0,1,R)
    p=lam@Q; obj=lam@a; lam=lam.copy()
    while (lam>1e-13).sum()>m:
        idx=np.where(lam>1e-13)[0]; M=np.vstack([Q[idx].T]); 
        v=np.linalg.svd(M)[2][-1]; 
        if v@a[idx]<0: v=-v
        neg=v<-1e-14; tt=(lam[idx][neg]/-v[neg]).min(); lam[idx]=lam[idx]+tt*v; lam[lam<1e-13]=0
    assert np.allclose(lam@Q,p) and abs(lam.sum()-1)<1e-9 and lam@a>=obj-1e-9
print("Caratheodory support reduction: 500 random splittings reduced to <= |K| atoms, barycenter kept, objective not decreased")
