"""Checks for Blackadar-Rordam, 'On the OpenAI resolution of the quasitrace problem for C*-algebras', arXiv:2612.08292.
1. Proposition 3.2 numerically: for random completely positive 2-dimension expanders phi: M_d1 -> M_d2 (random Kraus
   operators, d2 >= 2 d1) and eta in (1,2), minimise G(h) = log det(1 + phi(h)) - eta log det h over positive h and check
   that y_i = eta^{-1/2} h2^{-1/2} x_i h1^{1/2} satisfy sum y_i^* y_i = 1 and sum y_i y_i^* <= 1/eta.
2. Corollary 4.4(i): the dimension count (4.4) with dE = 2l, dF = l, t = 2s is equivalent to s < (n-4)/(2n-5) l.
3. Proposition 4.7 bookkeeping, exactly in integers for 1 <= m <= 12, 1 <= R <= 12: (4.7), d_j = sum_i alpha_{i,j}, the
   Euler-class inequality 2 m d0 > beta0, beta_i = k_i, ell0 >= 40 m so that 7m < ell0/5, d < (28/3) m d_j, and the
   Step-2 inequality (s)(7/2 d_j - 2s) - s(d_j - s) > d for all 7m <= s <= d_j (checked at the endpoints of the concave range).
4. Lemma 2.4 numerically: from near-isometries w1, w2 build partial isometries v1, v2 with v_i^* v_i = p and v1 v1^* ⊥ v2 v2^*.
"""
import numpy as np, sympy as sp
from fractions import Fraction as Fr
from scipy.optimize import minimize
from scipy.linalg import sqrtm, expm, logm
rng=np.random.default_rng(3)
print("== 1. Proposition 3.2 (operator scaling for dimension expanders)")
def herm(v,d):
    A=np.zeros((d,d),complex); iu=np.triu_indices(d)
    k=len(iu[0]); A[iu]=v[:k]+1j*v[k:2*k]; A=(A+A.conj().T)/2; return A
def run(d1,d2,n,eta):
    X=[(rng.normal(size=(d2,d1))+1j*rng.normal(size=(d2,d1))) for _ in range(n)]
    phi=lambda h: sum(x@h@x.conj().T for x in X)
    def G(v):
        h=expm(herm(v,d1)); s1=np.linalg.slogdet(np.eye(d2)+phi(h))[1]; s2=np.linalg.slogdet(h)[1]; return s1-eta*s2
    k=len(np.triu_indices(d1)[0]); res=minimize(G,np.zeros(2*k),method='BFGS',options={'gtol':1e-11,'maxiter':20000})
    h1=expm(herm(res.x,d1)); h2=np.eye(d2)+phi(h1)
    h2m=np.linalg.inv(sqrtm(h2)); h1p=sqrtm(h1)
    Y=[eta**-0.5*h2m@x@h1p for x in X]
    A=sum(y.conj().T@y for y in Y); B=sum(y@y.conj().T for y in Y)
    return np.abs(A-np.eye(d1)).max(), np.linalg.eigvalsh(B).max()*eta
worst=(0,0)
for t in range(40):
    d1=int(rng.integers(1,4)); d2=2*d1+int(rng.integers(0,3)); n=int(rng.integers(2,5)); eta=float(rng.uniform(1.05,1.95))
    e1,e2=run(d1,d2,n,eta); worst=(max(worst[0],e1),max(worst[1],e2))
print(f" 40 random cases: max |sum y*y - 1| = {worst[0]:.2e}; max eta*||sum y y*|| = {worst[1]:.6f} (should be <= 1)")
print("== 2. Corollary 4.4(i) dimension count")
n,l,s=sp.symbols('n l s',positive=True)
expr=sp.expand((n*s-2*s)*(l-2*s)-s*(2*l-s))
print(" (ns-2s)(l-2s) - s(2l-s) =", sp.factor(expr), " -> positive iff (n-4) l > (2n-5) s")
print("== 3. Proposition 4.7 bookkeeping")
ok=True; bad=[]
for m in range(1,13):
  for R in range(1,13):
    d0=40*m*2**R
    a={}
    for j in range(R+1): a[(0,j)]=40*m*2**(R-j)
    for i in range(1,R+1):
      for j in range(i,R+1): a[(i,j)]=280*m*2**(R+3*i-j-3)
    d={j:40*m*2**(R+2*j) for j in range(R+1)}
    k={i:m*sum(a[(i,j)] for j in range(i,R+1)) for i in range(1,R+1)}
    c1=all(a[(i,j)]==2*a[(i,j+1)] for j in range(R) for i in range(j+1))
    c2=all(2*a[(j+1,j+1)]==7*d[j] for j in range(R))
    c3=all(d[j]==sum(a[(i,j)] for i in range(j+1)) for j in range(R+1))
    beta0=m*sum(a[(0,j)] for j in range(R+1)); c4=(2*m*d0>beta0) and beta0==40*m*m*(2**(R+1)-1)
    c5=all(min(a[(i,j+1)] for i in range(j+1))>=40*m and 7*m*5<min(a[(i,j+1)] for i in range(j+1)) for j in range(R))
    c6=True; c7=True
    for j in range(R):
      dd=sum(k[i] for i in range(1,j+2))
      c6&= Fr(dd) < Fr(28,3)*m*d[j]
      f=lambda s_: Fr(s_)*(Fr(7,2)*d[j]-2*s_)-Fr(s_)*(d[j]-s_)   # = s(5/2 d_j - s), concave in s
      c7&= min(f(7*m),f(d[j]))>dd and 2*d[j] <= Fr(7,2)*d[j]
    if not all([c1,c2,c3,c4,c5,c6,c7]): ok=False; bad.append((m,R,[c1,c2,c3,c4,c5,c6,c7]))
print(" all identities and inequalities hold for 1<=m,R<=12:", ok, bad[:3])
print("== 4. Lemma 2.4")
def lemma24(D=10,r=2,eps=0.15):
    U,_=np.linalg.qr(rng.normal(size=(D,D))+1j*rng.normal(size=(D,D)))
    p=np.zeros((D,D),complex); p[:r,:r]=np.eye(r)
    # near-isometries from p: columns 0..r-1 mapped near orthogonal subspaces
    W1=np.zeros((D,D),complex); W2=np.zeros((D,D),complex)
    W1[:, :r]=U[:, 2*r:3*r]+eps*rng.normal(size=(D,r))/np.sqrt(D); W2[:, :r]=U[:, 3*r:4*r]+eps*rng.normal(size=(D,r))/np.sqrt(D)+0.1*W1[:, :r]
    dl=max(np.linalg.norm(W1.conj().T@W1-p,2),np.linalg.norm(W2.conj().T@W2-p,2),np.linalg.norm(W2.conj().T@W1,2))
    if dl>=0.5: return None
    def fpol(W):
        Mx=W.conj().T@W; w,V=np.linalg.eigh(Mx); fw=np.where(w>1e-9,1/np.sqrt(np.maximum(w,1e-30)),0); return W@V@np.diag(fw)@V.conj().T
    u1,u2=fpol(W1),fpol(W2); q1=u1@u1.conj().T; q2=u2@u2.conj().T
    # z: partial isometry with z^*z = q1, zz^* <= 1-q2 : polar part of (1-q2) q1
    T=(np.eye(D)-q2)@q1; Uu,S,Vh=np.linalg.svd(T); rk=(S>1e-9).sum(); z=Uu[:,:rk]@Vh[:rk,:]
    v1=z@u1; v2=u2
    return dl, np.abs(v1.conj().T@v1-p).max(), np.abs(v2.conj().T@v2-p).max(), np.abs((v1@v1.conj().T)@(v2@v2.conj().T)).max()
outs=[o for o in (lemma24() for _ in range(200)) if o]
print(f" {len(outs)} cases with delta<1/2: max errors v1*v1-p {max(o[1] for o in outs):.1e}, v2*v2-p {max(o[2] for o in outs):.1e}, (v1v1*)(v2v2*) {max(o[3] for o in outs):.1e}")
