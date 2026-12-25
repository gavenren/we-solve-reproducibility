# con_c2c1e391: exact check of the IRLS stagnation counterexample (Kummerle-Maly Alg. 2.1, r=s=1)
import sympy as sp, itertools, numpy as np
R=sp.Rational
G=sp.Matrix([[R(242,425),R(49,100),R(12,25),R(12,25)],
             [R(49,100),R(69,50),R(-271,1200),R(-271,1200)],
             [R(12,25),R(-271,1200),R(4,3),R(59,180)],
             [R(12,25),R(-271,1200),R(59,180),R(4,3)]])
h=sp.Matrix([17,-8,-6,-6]); print('G h =',list(G*h),' rank G =',G.rank())
ev=G.eigenvals(); print('eigenvalues of G (numeric):',sorted(float(sp.re(sp.N(e))) for e in ev for _ in range(ev[e])))
print('G PSD (all principal minors >= 0):',all(G.extract(list(S),list(S)).det()>=0 for k in range(1,5) for S in itertools.combinations(range(4),k)))
# full 8x8 operator M on R^{4x2}, coordinates (i,j) row-major; active = (0,0),(1,1),(2,0),(3,1)
act=[(0,0),(1,1),(2,0),(3,1)]; idx=lambda i,j:2*i+j
M=sp.eye(8)
for a,(i,j) in enumerate(act):
    for b,(k,l) in enumerate(act): M[idx(i,j),idx(k,l)]=G[a,b]
print('rank M =',M.rank())
# determinant certificates and joint RIP over all two-row supports
tab={}
for i,j in itertools.combinations(range(4),2):
    Dm=(G[i,i]-R(1,3))*(G[j,j]-R(1,3))-G[i,j]**2; Dp=(R(5,3)-G[i,i])*(R(5,3)-G[j,j])-G[i,j]**2; tab[(i+1,j+1)]=(Dm,Dp)
print('D-/D+ table:',{k:(str(a),str(b)) for k,(a,b) in tab.items()})
Mf=np.array(M.tolist(),dtype=float); worst=0
for rows in itertools.combinations(range(4),2):
    S=[idx(i,j) for i in rows for j in range(2)]; e=np.linalg.eigvalsh(Mf[np.ix_(S,S)]); worst=max(worst,abs(e-1).max())
print('joint RIP delta_(2,2) over all two-row supports: %.10f (< 2/3: %s)'%(worst,worst<2/3))
# trajectory
X=sp.zeros(4,2); X[0,0]=1
Xb=sp.Matrix([[8,0],[0,8],[6,0],[0,6]])/25; H=X-Xb
vec=lambda Z: sp.Matrix([Z[i,j] for i in range(4) for j in range(2)])
print('A*A H = 0:',list(M*vec(H))==[0]*8,'  <Xb,H> =',(vec(Xb).T*vec(H))[0],'  ||H||^2 =',(vec(H).T*vec(H))[0])
print('singular values of Xb:',[sp.nsimplify(s) for s in Xb.singular_values()],' row norms:',[sp.sqrt(sum(Xb[i,j]**2 for j in range(2))) for i in range(4)])
# simulate Algorithm 2.1 numerically from scratch with the source weight definitions
from numpy.linalg import svd, norm
w,V=np.linalg.eigh(Mf); A=(V[:,w>1e-12]*np.sqrt(w[w>1e-12])).T   # A^T A = M, 7x8
y=A@np.array(vec(X).T.tolist()[0],dtype=float)
def wls(Wm):  # argmin <x,W x> s.t. A x = y
    Wi=np.linalg.inv(Wm); return Wi@A.T@np.linalg.solve(A@Wi@A.T,y)
def weight(Xk,eps,dlt):
    U,s,Vt=svd(Xk); Wlr=np.zeros((8,8))
    for c in range(8):
        Z=np.zeros(8); Z[c]=1; Z=Z.reshape(4,2)
        L=U@np.diag([1/max(si/eps,1) if si>eps else 1 for si in np.r_[s,np.zeros(4-len(s))]])@U.T  # left factor
        Rm=Vt.T@np.diag([1/max(si/eps,1) if si>eps else 1 for si in s])@Vt
        Wlr[:,c]=(L@Z@Rm).ravel()
    ws=np.array([1/max(norm(Xk[i])**2/dlt**2,1) for i in range(4)])
    Wsp=np.kron(np.diag(ws),np.eye(2))
    return Wlr+Wsp
Wm=np.eye(8); eps=dlt=np.inf
for k in range(1,8):
    x=wls(Wm); Xk=x.reshape(4,2); s=svd(Xk,compute_uv=False); rn=sorted(norm(Xk,axis=1),reverse=True)
    eps=min(eps,s[1]); dlt=min(dlt,rn[1]); Wm=weight(Xk,eps,dlt)
    print(f'k={k}: ||X_k - Xbar|| = {norm(Xk-np.array(Xb.tolist(),dtype=float)):.2e}, eps={eps:.6f}, delta={dlt:.6f}, ||W-2I||={norm(Wm-2*np.eye(8)):.1e}')
# Proposition 2 sharpness example
t=2-sp.sqrt(2); q=2*(sp.sqrt(2)-1)
print('q/(2-q) =',sp.nsimplify(sp.simplify(q/(2-q))),' (1/sqrt2 =',sp.nsimplify(1/sp.sqrt(2)),')')
c=sp.sqrt(t)/2; U=sp.Matrix([[sp.sqrt(t),0],[0,sp.sqrt(t)],[sp.sqrt(1-t),0],[0,sp.sqrt(1-t)]]); Xb2=c*U; H2=X-Xb2
print('Prop2 example: ||Xb||^2 =',sp.simplify((vec(Xb2).T*vec(Xb2))[0]),' <Xb,X*> =',sp.simplify(Xb2[0,0]),' t/2 =',sp.simplify(t/2),
      ' top two row norms =',[sp.simplify(sp.sqrt(sum(Xb2[i,j]**2 for j in range(2)))) for i in range(2)])
