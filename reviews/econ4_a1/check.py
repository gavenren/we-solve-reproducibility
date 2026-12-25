# ECON-4-A1 checks: polymatrix NE = ker A cap cube; affine section feasibility; payoff-limit examples;
# (U,L,M,R) Nash set; Hopf identity ||F(z)|| = |z|^2.
import numpy as np, itertools
from fractions import Fraction as Fr
rng=np.random.default_rng(4)
def nash_violation(A,x):  # advantage d=(Ax); NE iff d_i>0 => x_i=1, d_i<0 => x_i=0
    d=A@x; return max([0]+[d[i]*(1-x[i]) if d[i]>0 else -d[i]*x[i] for i in range(len(x))])
bad=0; tested=0
for n in range(3,7):
    for _ in range(40):
        B=rng.normal(size=(n,n)); A=B-B.T
        # project to A1=0 keeping skew: A <- A - (A1 1^T + 1 (A1)^T)/n ... use P A P with P=I-11^T/n
        P=np.eye(n)-np.ones((n,n))/n; A=P@A@P
        assert np.allclose(A,-A.T) and np.allclose(A@np.ones(n),0)
        # brute force: pure/mixed candidates: each coordinate in {0,1} or interior; for interior set I, need (Ax)_I=0
        for pat in itertools.product([0,1,2],repeat=n):
            I=[i for i in range(n) if pat[i]==2]; x=np.array([float(p) if p<2 else 0. for p in pat])
            if I:
                # solve (A x)_I = 0 for x_I given fixed others; take least squares + nullspace sample
                M=A[np.ix_(I,I)]; rhs=-A[np.ix_(I,[i for i in range(n) if i not in I])]@x[[i for i in range(n) if i not in I]]
                sol,res,rk,_=np.linalg.lstsq(M,rhs,rcond=None)
                if np.linalg.norm(M@sol-rhs)>1e-9: continue
                N=np.linalg.svd(M)[2][rk:].T
                for _k in range(5):
                    xi=sol+(N@rng.normal(size=N.shape[1]) if N.shape[1] else 0)
                    if np.all(xi>1e-9) and np.all(xi<1-1e-9):
                        y=x.copy(); y[I]=xi; tested+=1
                        if nash_violation(A,y)<1e-9 and np.linalg.norm(A@y)>1e-7: bad+=1
            else:
                tested+=1
                if nash_violation(A,x)<1e-9 and np.linalg.norm(A@x)>1e-7: bad+=1
print('polymatrix: candidate equilibria tested',tested,'; NE outside ker A:',bad)
# affine section for the cyclic 3x3 example, exact rationals
A=[[0,1,-1],[-1,0,1],[1,-1,0]]
ok=True
for t in [Fr(0),Fr(1,3),Fr(1),Fr(7,10)]:
    for dl in [Fr(1,100),Fr(1,7),Fr(2,5)]:
        s=t+dl*(1-2*t)
        x=[s,s,s]; d=[sum(A[i][j]*x[j] for j in range(3)) for i in range(3)]
        ok&= all(v==0 for v in d) and dl<=s<=1-dl
print('cyclic example affine section exact checks pass:',ok)
# payoff-limit examples: constrained equilibrium for interior eta, by best-response logic on a grid of eta
def constrained_eq(U1,U2,e1,e2,grid=201):
    # 2x2: x=Pr(row0) in [e1[0],1-e1[1]], y=Pr(col0) in [e2[0],1-e2[1]]; brute force grid of exact BR check
    out=[]
    for x in np.linspace(e1[0],1-e1[1],grid):
        for y in np.linspace(e2[0],1-e2[1],grid):
            a=(U1[0]@[y,1-y])-(U1[1]@[y,1-y]); b=(np.array([x,1-x])@U2[:,0])-(np.array([x,1-x])@U2[:,1])
            okx=(a>1e-12 and x>=1-e1[1]-1e-12) or (a<-1e-12 and x<=e1[0]+1e-12) or abs(a)<=1e-12
            oky=(b>1e-12 and y>=1-e2[1]-1e-12) or (b<-1e-12 and y<=e2[0]+1e-12) or abs(b)<=1e-12
            if okx and oky: out.append((x,y))
    return out
H0=(np.array([[1.,1.],[1.,0.]]),np.array([[1.,0.],[1.,0.]]))   # rows T,B ; cols L,R
G0=(np.array([[1.,0.],[0.,0.]]),np.array([[1.,0.],[0.,0.]]))   # rows U,D ; cols L,R
for name,(U1,U2) in [('H0 (T,B;L,R)',H0),('G0 (U,D;L,R)',G0)]:
    worst=0
    for _ in range(200):
        d=rng.uniform(0.001,0.2); t1=rng.dirichlet([1,1]); t2=rng.dirichlet([1,1]); e1=d*t1; e2=d*t2
        eq=constrained_eq(U1,U2,e1,e2,grid=41)
        worst=max(worst,len(eq)!=1 or abs(eq[0][0]-(1-e1[1]))>1e-9 or abs(eq[0][1]-(1-e2[1]))>1e-9)
    print(name,': unique constrained equilibrium = (1-eta1(row1), 1-eta2(col1)) at 200 interior perturbations:',not worst)
# (U,L,M,R) example Nash set on a grid
U1=np.array([[2,0,0],[0,0,0.]]);U2=np.array([[2,0,0],[0,0,0.]])
found=set()
for p in np.linspace(0,1,21):
    for q in itertools.product(np.linspace(0,1,11),repeat=2):
        if sum(q)>1+1e-9: continue
        y=np.array([q[0],q[1],1-sum(q)]); x=np.array([p,1-p])
        r=U1@y; c=x@U2
        if (x@r>=r.max()-1e-12) and (c@y>=c.max()-1e-12): found.add((round(p,3),round(q[0],3)))
print('(U,L,M,R) example: grid Nash points have (p,q(L)) in',sorted(found))
# Hopf identity
z=rng.normal(size=(1000,4)); z=z/np.linalg.norm(z,axis=1,keepdims=True)*rng.uniform(0,1,(1000,1))
z1=z[:,0]+1j*z[:,1]; z2=z[:,2]+1j*z[:,3]; w=z1*np.conj(z2)
F=np.c_[2*w.real,2*w.imag,abs(z1)**2-abs(z2)**2]
print('Hopf: max | ||F|| - |z|^2 | =',np.abs(np.linalg.norm(F,axis=1)-(abs(z1)**2+abs(z2)**2)).max())
