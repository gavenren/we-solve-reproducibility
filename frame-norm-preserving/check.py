# Check: S(F,c) = {cU} (c>0) iff the rank-one matrices f_i f_i^* span all Hermitian (or real symmetric) matrices.
import numpy as np
rng=np.random.default_rng(1)
def herm_basis_dim(N,cx): return N*N if cx else N*(N+1)//2
def vec(A,cx):  # real coordinates of a Hermitian/symmetric matrix
    # orthonormal coordinates for the Frobenius inner product <A,B>=Re tr(A B^*)
    n=A.shape[0]; d=np.diag_indices(n); o=np.triu_indices(n,1)
    v=[A[d].real, np.sqrt(2)*A[o].real]
    if cx: v.append(np.sqrt(2)*A[o].imag)
    return np.concatenate(v)
def test(N,M,cx,c=1.3):
    F=rng.standard_normal((M,N))+(1j*rng.standard_normal((M,N)) if cx else 0)
    R=np.array([vec(np.outer(f,f.conj()),cx) for f in F])
    r=np.linalg.matrix_rank(R)
    _,_,Vt=np.linalg.svd(R); dim=herm_basis_dim(N,cx)
    if r==dim: return r,dim,None
    # build Hermitian A orthogonal to all f f^* (a null vector), then T = sqrt(c^2 I + eps A)
    w=Vt[-1]; A=np.zeros((N,N),complex if cx else float); o=np.triu_indices(N,1); k=len(o[0])
    A[np.diag_indices(N)]=w[:N]
    A[o]=w[N:N+k]/np.sqrt(2)
    if cx: A[o]+=1j*w[N+k:]/np.sqrt(2)
    A=A+np.triu(A,1).conj().T
    # check orthogonality <A f,f>=0
    assert max(abs(f.conj()@A@f) for f in F)<1e-9
    eps=0.5*c*c/np.abs(np.linalg.eigvalsh(A)).max()
    ev,U=np.linalg.eigh(c*c*np.eye(N)+eps*A); T=U@np.diag(np.sqrt(ev))@U.conj().T
    ratio=[np.linalg.norm(T@f)/np.linalg.norm(f) for f in F]
    nonunit=np.linalg.norm(T.conj().T@T/c**2-np.eye(N))
    return r,dim,(max(abs(np.array(ratio)-c)),nonunit)
for cx in (False,True):
    for N in (2,3,4,5):
        d=herm_basis_dim(N,cx)
        for M in (d-1,d):
            print('complex' if cx else 'real',N,M,test(N,M,cx))
