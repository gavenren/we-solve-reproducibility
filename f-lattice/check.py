"""F-lattice checks (record's convention: at (i,j) with i+j even the two outgoing neighbours are (i+-1,j);
with i+j odd they are (i,j+-1); Delta_F u = sum over outgoing neighbours - 2u).
 (1) H = floor((i^2-j^2)/2), K = ij, J = floor((i^2+2ij-j^2)/4) - floor(j/2) are F-harmonic on [-R,R]^2;
     u - (1/2) x^T M x is bounded, with M = M(2,0,0), M(0,2,0), M(1,1,0) respectively;
 (2) apex representatives for M(p,q,0), p = q mod 2, |p|,|q| <= 6: harmonic, integer-valued, bounded error;
 (3) diagonal slice: diag(r,s) = M(r-s, 0, r+s); dist((a,0), Lambda) = dist(a, 2Z) (grid check);
     0 and diag(1,-1) feasible, diag(1/2,-1/2) not, under Theorem 1.1 of Bou-Rabee.
 (4) control: the opposite orientation convention (vertical at even) makes H not harmonic."""
from fractions import Fraction as F
import math
R=60
def lapF(u,i,j,swap=False):
    even=(i+j)%2==0
    if swap: even=not even
    if even: return u(i+1,j)+u(i-1,j)-2*u(i,j)
    return u(i,j+1)+u(i,j-1)-2*u(i,j)
H=lambda i,j:(i*i-j*j)//2
K=lambda i,j:i*j
J=lambda i,j:(i*i+2*i*j-j*j)//4-j//2
def M(a,b,c): return (F(c+a,2),F(b,2),F(c-a,2))
def quad(Mx,i,j):
    m11,m12,m22=Mx; return (m11*i*i+2*m12*i*j+m22*j*j)/2
for name,u,Mx in [("H",H,M(2,0,0)),("K",K,M(0,2,0)),("J",J,M(1,1,0))]:
    assert all(lapF(u,i,j)==0 for i in range(-R,R+1) for j in range(-R,R+1)), name
    err=max(abs(u(i,j)-quad(Mx,i,j)) for i in range(-R,R+1) for j in range(-R,R+1))
    print(f"{name}: F-harmonic on [-{R},{R}]^2, sup |u - x^T M x/2| = {err}")
worst=0
for p in range(-6,7):
    for q in range(-6,7):
        if (p-q)%2: continue
        if p%2==0: u=lambda i,j,p=p,q=q:(p//2)*H(i,j)+(q//2)*K(i,j)
        else: u=lambda i,j,p=p,q=q:J(i,j)+((p-1)//2)*H(i,j)+((q-1)//2)*K(i,j)
        Mx=M(p,q,0)
        assert all(lapF(u,i,j)==0 for i in range(-25,26) for j in range(-25,26))
        e=max(abs(u(i,j)-quad(Mx,i,j)) for i in range(-25,26) for j in range(-25,26)); worst=max(worst,e)
print("apex representatives M(p,q,0), p=q mod 2, |p|,|q|<=6: all F-harmonic integer; max sup error",worst)
def dist_lambda(a,b):
    best=1e9
    for p in range(math.floor(a)-3,math.floor(a)+4):
        for q in range(math.floor(b)-3,math.floor(b)+4):
            if (p-q)%2==0: best=min(best,math.hypot(a-p,b-q))
    return best
mx=max(abs(dist_lambda(a/100,0)-min(abs(a/100-2*k) for k in range(-10,11))) for a in range(-800,801))
print("dist((a,0),Lambda) = dist(a,2Z) on a in [-8,8] step .01: max discrepancy",mx)
feas=lambda r,s: (r+s)<=-dist_lambda(r-s,0)+1e-12
print("diag(0,0) feasible:",feas(0,0),"; diag(1,-1):",feas(1,-1),"; diag(1/2,-1/2):",feas(.5,-.5))
print("control (opposite orientation): H harmonic?",all(lapF(H,i,j,swap=True)==0 for i in range(-5,6) for j in range(-5,6)))
Ht=lambda i,j:H(i+1,j)
print("opposite orientation is the translate by (1,0): H(i+1,j) harmonic there?",all(lapF(Ht,i,j,swap=True)==0 for i in range(-R,R+1) for j in range(-R,R+1)))
