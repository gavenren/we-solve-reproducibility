"""Independent checks for Horak-Kruzik, arXiv:2612.37925 (Ball's Problem 8).

Reference coordinates X=(r,t,z) are Cartesian.  y(r,t,z)=(r cos t, r sin t, k t+z).
Checks:
 1. det Dy = r, and Div DWq(Dy) = 0 symbolically (Lemma 2.2), W_q = |F|^2/2 + eps/2 |cof F|^2 + J^2/2.
 2. Lemma 4.1: j1 = cof Dy : Dv equals A for the explicit field (11).
 3. Numerical quadrature of the exact second variation Q(v) = int D^2 Wq(Dy)[Dv,Dv]
    (no use of the paper's identity (10) or bound (12)), compared with N^2 = ||v_perp||^2.
 4. The one-dimensional norm ratios and the constants h0, cr, ct, cz of Section 4.
"""
import sympy as sp, numpy as np
r,t,z,eps,k=sp.symbols('r t z epsilon k',real=True)
X=[r,t,z]
def cof(M): return M.adjugate().T
def Wq(F): return (F.norm()**2)/2+eps/2*(cof(F).norm()**2)+F.det()**2/2
y=sp.Matrix([r*sp.cos(t),r*sp.sin(t),k*t+z])
Dy=y.jacobian(X)
print('det Dy =',sp.simplify(Dy.det()))
# first Piola stress via symbolic matrix derivative
Fs=sp.Matrix(3,3,lambda i,j: sp.Symbol(f'F{i}{j}',real=True))
W=sp.expand((sum(Fs[i,j]**2 for i in range(3) for j in range(3)))/2+eps/2*sum(c**2 for c in cof(Fs))+Fs.det()**2/2)
P=sp.Matrix(3,3,lambda i,j: sp.diff(W,Fs[i,j]))
sub={Fs[i,j]:Dy[i,j] for i in range(3) for j in range(3)}
PS=P.subs(sub)
div=[sp.simplify(sum(sp.diff(PS[i,a],X[a]) for a in range(3))) for i in range(3)]
print('Div DWq(Dy) =',div)
# Section 4 field
Lr,Lt,Lz=30,2*sp.pi,10
f=sp.cos(sp.pi*(r-80)/(2*Lr))**2; g=sp.cos(sp.pi*t/(2*Lt))**2
chi=sp.sin(sp.pi*z/Lz); p=-(Lz/sp.pi)*(1+sp.cos(sp.pi*z/Lz))
U=f*g*sp.cos(t/2); V=-f*g*sp.sin(t/2)
A=U*chi; Bc=V*chi; C=(k*V/r)*chi-(sp.diff(U,r)+sp.diff(V,t)/r)*p
e=sp.Matrix([sp.cos(t),sp.sin(t),0]); n=sp.Matrix([-sp.sin(t),sp.cos(t),0]); e3=sp.Matrix([0,0,1])
v=A*e+Bc*n+C*e3
Dv=v.jacobian(X)
j1=sp.simplify((cof(Dy).multiply_elementwise(Dv)).applyfunc(lambda q:q).values() and sum(cof(Dy)[i,j]*Dv[i,j] for i in range(3) for j in range(3)))
print('j1 - A =',sp.simplify(sp.expand_trig(j1-A)))
# numerics
kv=12; ev=1e-6
fDy=sp.lambdify(X,Dy.subs(k,kv).tolist(),'numpy'); fDv=sp.lambdify(X,Dv.subs(k,kv).tolist(),'numpy')
fvp=sp.lambdify(X,(A**2+Bc**2),'numpy')
def cofn(M):
    return np.stack([np.cross(M[...,:,1],M[...,:,2]),np.cross(M[...,:,2],M[...,:,0]),np.cross(M[...,:,0],M[...,:,1])],axis=-1)
def Wqn(F):
    J=np.linalg.det(F); return 0.5*(F**2).sum((-1,-2))+ev/2*(cofn(F)**2).sum((-1,-2))+0.5*J**2
def second(F,H):
    # Wq(F+hH) is a degree-6 polynomial in h: recover the h^2 coefficient exactly by interpolation
    hs=np.array([-3,-2,-1,0,1,2,3],float)*0.5
    vals=np.stack([Wqn(F+h*H) for h in hs],-1)
    Vm=np.vander(hs,7,increasing=True)
    coef=np.linalg.solve(Vm,vals[...,None].swapaxes(-1,-2).reshape(-1,7).T).T
    return 2*coef[:,2].reshape(F.shape[:-2])
def quad(nr,nt,nz):
    xr,wr=np.polynomial.legendre.leggauss(nr); xt,wt=np.polynomial.legendre.leggauss(nt); xz,wz=np.polynomial.legendre.leggauss(nz)
    R=80+30*xr; T=2*np.pi*xt; Z=10*xz
    RR,TT,ZZ=np.meshgrid(R,T,Z,indexing='ij'); WW=np.einsum('i,j,k->ijk',wr*30,wt*2*np.pi,wz*10)
    def arr(fn):
        out=fn(RR,TT,ZZ)
        return np.moveaxis(np.array([[np.broadcast_to(np.asarray(c,float),RR.shape) for c in row] for row in out]),(0,1),(-2,-1))
    F=arr(fDy); H=arr(fDv)
    q=second(F,H); N2=(fvp(RR,TT,ZZ)*WW).sum()
    return (q*WW).sum(), N2, (H**2).sum((-1,-2)).__mul__(WW).sum()
for m in [(24,48,24),(40,80,40)]:
    Q,N2,Dv2=quad(*m)
    print(f'grid {m}: Q={Q:.6f}  N^2={N2:.6f}  Q/N^2={Q/N2:.6f}  ||Dv||^2/N^2={Dv2/N2:.6f}')
# constants of Section 4
pi=np.pi; Lr,Lt,Lz,m0=30,2*pi,10,50
d1=pi/(np.sqrt(3)*Lr); d2=pi**2/(np.sqrt(3)*Lr**2); a1=pi/(np.sqrt(3)*Lt); a2=pi**2/(np.sqrt(3)*Lt**2); z1=pi/Lz; P0=np.sqrt(3)*Lz/pi
t1=a1+0.5; t2=a2+a1+0.25
h0=d1**2+a1**2+0.25+z1**2
cr=kv*d1/m0+1/m0**2+P0*(d2+d1*t1/m0+t1/m0**2)
ct=kv*t1/m0+P0*(d1*t1+t2/m0)
cz=kv*z1/m0+d1+t1/m0
bound=(1+3*ev*12246)*(h0+cr**2+ct**2+cz**2)-1
print(f'h0={h0:.5f} cr={cr:.5f} ct={ct:.5f} cz={cz:.5f}  bound on Q/N^2 = {bound:.5f}')
# one-dimensional norm ratios numerically
from scipy.integrate import quad as q1
def nrm(fn,a,b): return np.sqrt(q1(lambda s: fn(s)**2,a,b,limit=200)[0])
F1=lambda s: np.cos(pi*(s-80)/(2*Lr))**2; F1p=lambda s: -pi/(2*Lr)*np.sin(pi*(s-80)/Lr); F1pp=lambda s: -pi**2/(2*Lr**2)*np.cos(pi*(s-80)/Lr)
print('||f\'||/||f|| =',nrm(F1p,50,110)/nrm(F1,50,110),'vs d1=',d1,'; ||f\'\'||/||f|| =',nrm(F1pp,50,110)/nrm(F1,50,110),'vs d2=',d2)
Ch=lambda s: np.sin(pi*s/Lz); Pz=lambda s: -(Lz/pi)*(1+np.cos(pi*s/Lz))
print('||p||/||chi|| =',nrm(Pz,-10,10)/nrm(Ch,-10,10),'vs P0=',P0)
