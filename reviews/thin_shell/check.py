"""Checks for Chen-Klartag, 'Digesting the proof of the sharp thin-shell inequality', arXiv:2607.23307.
1. Lemma 3.1 identity LH + H = A + Q in dimension 2, symbolically, as a consequence of the
   Monge-Ampere equation psi - V(grad psi) + log det H = 0 (difference = d_i d_j of that equation).
2. Lemma 3.5 algebra (q2 - d2 = cyclic form) on random symmetric 3-tensors.
3. Lemma 4.2 moment formulas (26), (27) and Corollary 1.3 algebra, symbolically in k.
4. Exact Var|X|^2 for the isotropic regular simplex (Dirichlet moments) = 4n(n+1)^2/((n+3)(n+4)).
5. Monte Carlo: Var|X|^2 / n for isotropised uniform points in random polytopes, cube, ball, cross-polytope.
6. Example 3.6 integral and Var(Z^2)=8 for centred exponential.
"""
import sympy as sp, numpy as np, itertools, math
rng=np.random.default_rng(1)
print("== 1. Lemma 3.1 in dimension 2")
x1,x2=sp.symbols('x1 x2'); X=[x1,x2]
psi=sp.Function('psi')(x1,x2)
y1,y2=sp.symbols('y1 y2'); V=sp.Function('V')
g=[sp.diff(psi,v) for v in X]
H=sp.Matrix(2,2,lambda i,j: sp.diff(psi,X[i],X[j])); Hi=H.inv()
Vs=lambda expr: expr.subs({y1:g[0],y2:g[1]},simultaneous=True)
Vy=[sp.diff(V(y1,y2),y) for y in (y1,y2)]
Vyy=sp.Matrix(2,2,lambda a,b: sp.diff(V(y1,y2),(y1,y2)[a],(y1,y2)[b]))
F=psi - V(g[0],g[1]) + sp.log(H.det())
L=lambda u: sum(Hi[a,b]*sp.diff(u,X[a],X[b]) for a in range(2) for b in range(2)) - sum(Vs(Vy[k])*sp.diff(u,X[k]) for k in range(2))
A=H*Vyy.applyfunc(Vs)*H
dH=[H.diff(v) for v in X]
ok=True
for i in range(2):
  for j in range(i,2):
    Q=(Hi*dH[i]*Hi*dH[j]).trace()
    lhs=L(H[i,j])+H[i,j]-A[i,j]-Q
    diff=sp.simplify(sp.expand(lhs - sp.diff(F,X[i],X[j])))
    print(f" (i,j)=({i},{j}): LH+H-A-Q - d_i d_j F simplifies to", diff); ok &= (diff==0)
print(" identity holds:",ok)
print("== 2. Lemma 3.5 on random tensors")
mx=0
for t in range(2000):
  n=rng.integers(1,6); lam=rng.uniform(0.05,5,n)
  P=rng.normal(size=(n,n,n)); P=sum(P.transpose(p) for p in itertools.permutations(range(3)))/6
  d2=sum(P[a,i,j]**2/lam[a] for a in range(n) for i in range(n) for j in range(n))
  q2=sum(lam[a]/(lam[i]*lam[j])*P[a,i,j]**2 for a in range(n) for i in range(n) for j in range(n))
  cyc=sum(P[a,i,j]**2/(lam[a]*lam[i]*lam[j])*((lam[a]-lam[i])**2+(lam[i]-lam[j])**2+(lam[j]-lam[a])**2) for a in range(n) for i in range(n) for j in range(n))/6
  mx=max(mx,abs(q2-d2-cyc)/(1+abs(cyc)))
print(" max rel error q2-d2 vs cyclic form:",mx)
print("== 3. Lemma 4.2 and Corollary 1.3")
k,v,s=sp.symbols('k v s',positive=True)
# Gamma(k) raw moments
m=lambda r: sp.rf(k,r)
EG2c2=sp.expand(m(4)-2*k*m(3)+k**2*m(2))
EGc4=sp.expand(m(4)-4*k*m(3)+6*k**2*m(2)-4*k**3*m(1)+k**4)
print(" E G^2(G-k)^2 - k(k+1)(k+6) =",sp.factor(EG2c2-k*(k+1)*(k+6)), "; E(G-k)^4 - 3k(k+2) =",sp.factor(EGc4-3*k*(k+2)))
EU=k-1; EU2=v+(k-1)**2
EY4=m(4)/(k*(k+1))**2*EU2 + 2*EU*EG2c2/(k*(k+1)*k) + EGc4/k**2
print(" Var|Y|^2 - formula (26) =",sp.simplify(EY4-k**2-(k+3)/(k*(k+1))*((k+2)*v+4*k**2)))
# third moments: T(Y)_ijl, T_ijk, T_ikk, T_kkk
print(" T_ijl factor:",sp.simplify(m(3)/(k*(k+1))**sp.Rational(3,2)-(k+2)/sp.sqrt(k*(k+1))))
print(" T_ijk (i=j):",sp.simplify((m(3)-k*m(2))/(k*(k+1))/sp.sqrt(k)-2/sp.sqrt(k)))
print(" T_ikk:",sp.simplify(0), "(E X_i=0)", " T_kkk:",sp.simplify((m(3)-3*k*m(2)+3*k**2*m(1)-k**3)/k**sp.Rational(3,2)-2/sp.sqrt(k)))
T2=sp.symbols('T2')
HS=(k+2)**2/(k*(k+1))*T2+3*(k-1)*4/k+4/k
print(" ||T(Y)||^2 - (27) =",sp.simplify(HS-((k+2)**2/(k*(k+1))*T2+12-8/k)))
vb=sp.solve(sp.Eq((k+3)/(k*(k+1))*((k+2)*v+4*k**2),8*k),v)[0]
print(" Var bound from 8k:",sp.factor(vb), " equals 4k^2(k-1)/((k+2)(k+3)):",sp.simplify(vb-4*k**2*(k-1)/((k+2)*(k+3)))==0)
tb=sp.solve(sp.Eq((k+2)**2/(k*(k+1))*T2+12-8/k,4*k),T2)[0]
print(" T bound:",sp.factor(tb), " equals 4(k-1)(k-2)(k+1)/(k+2)^2:",sp.simplify(tb-4*(k-1)*(k-2)*(k+1)/(k+2)**2)==0)
print("== 4. exact isotropic regular simplex")
def simplex_var(n):
  k=n+1; Vt=np.eye(k)-1.0/k   # vertices e_r - centroid in R^k (rank n), regular simplex
  # X = sum w_r v_r, w ~ Dirichlet(1..1). Cov = Vt^T Cov(w) Vt ; isotropise by scaling (regular => cov is scalar on the hyperplane)
  # use exact Dirichlet moments via sympy rationals on |X|^2 = w^T M w with M = Vt Vt^T
  M=sp.Matrix(k,k,lambda i,j: sp.Rational(1 if i==j else 0) - sp.Rational(1,k))
  # E[w_i w_j]: (1+delta)/(k(k+1)); fourth moments of flat Dirichlet: prod(a_i!) * (k-1)!/(k-1+4)!
  from math import factorial
  def Em(alpha):
    num=1
    for a in alpha: num*=factorial(a)
    return sp.Rational(num*factorial(k-1),factorial(k-1+sum(alpha)))
  # |X|^2 = sum_i w_i^2 - 1/k (since sum w =1, M = I - J/k)
  # E|X|^2 and E|X|^4
  E2=k*Em([2])-sp.Rational(1,k)
  Ew4=k*Em([4])+k*(k-1)*Em([2,2])  # E (sum w_i^2)^2
  E4=Ew4-2*sp.Rational(1,k)*k*Em([2])+sp.Rational(1,k**2)
  var=E4-E2**2; sigma2=E2/n
  return sp.nsimplify(var/sigma2**2)
for n in [1,2,3,4,5,10,20,50]:
  r=simplex_var(n); f=sp.Rational(4*n*(n+1)**2,(n+3)*(n+4))
  print(f" n={n}: Var|X|^2/sigma^4 = {r} ; formula {f} ; equal {sp.simplify(r-f)==0} ; ratio to n: {float(r/n):.5f}")
print("== 5. Monte Carlo (ratio Var|X|^2 / (n sigma^4) after isotropisation)")
def iso(P):
  P=P-P.mean(0); C=np.cov(P.T); w,U=np.linalg.eigh(C); return P@U@np.diag(w**-0.5)@U.T
def ratio(P):
  Y=iso(P); r=(Y**2).sum(1); return r.var()/Y.shape[1]
from scipy.spatial import Delaunay
def unif_polytope(V,N):
  tri=Delaunay(V); S=tri.simplices; vol=np.abs(np.linalg.det(V[S[:,1:]]-V[S[:,:1]]))
  idx=rng.choice(len(S),N,p=vol/vol.sum()); w=rng.dirichlet(np.ones(V.shape[1]+1),N)
  return np.einsum('ni,nij->nj',w,V[S[idx]])
N=400000
for n in [2,3,4,5]:
  rs=[ratio(unif_polytope(rng.normal(size=(n+3+rng.integers(0,8),n)),N)) for _ in range(5)]
  print(f" n={n} random polytopes (hull of n+3..n+10 Gaussian points): max ratio {max(rs):.4f}  bound 4(n+1)^2/((n+3)(n+4)) = {4*(n+1)**2/((n+3)*(n+4)):.4f}")
for n in [5,20,100]:
  cube=ratio(rng.uniform(-1,1,(N,n)))
  g=rng.normal(size=(N,n)); ball=ratio(g/np.linalg.norm(g,axis=1,keepdims=True)*rng.uniform(0,1,(N,1))**(1/n))
  e=rng.exponential(size=(N,n+1)); s=e.sum(1,keepdims=True); cross=ratio((e[:,:n]/s)*rng.choice([-1,1],(N,n)))
  print(f" n={n}: cube {cube:.4f} (exact 0.8), ball {ball:.4f}, cross-polytope {cross:.4f}, simplex bound {4*(n+1)**2/((n+3)*(n+4)):.4f}")
print("== 6. exponential example")
import scipy.integrate as si
val=si.quad(lambda t: math.exp(2*t-math.exp(t)+t),-50,10)[0]
print(" int H^2 dnu for psi=e^t-t:",val, "; Var(Z^2) for Z=E-1:", 24-4*6+6*2-4+1-1)
