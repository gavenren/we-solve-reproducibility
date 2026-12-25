# ECON-4-A2 checks (independent code).
import numpy as np, itertools
from fractions import Fraction as F
rng=np.random.default_rng(42)
# (a) 2x2: every perfect equilibrium admits the clamp section (Theorem on 2x2 games), random degenerate games
def f_row(A,y): return (A[0,0]-A[1,0])*y+(A[0,1]-A[1,1])*(1-y)      # payoff(row action "1"=index0) - payoff(index1), y=Pr(col0)
def g_col(B,x): return (B[0,0]-B[0,1])*x+(B[1,0]-B[1,1])*(1-x)
def is_ne(A,B,x,y,tol=1e-12):
    f=f_row(A,y); g=g_col(B,x)
    okx=(f>tol and x==1) or (f<-tol and x==0) or abs(f)<=tol
    oky=(g>tol and y==1) or (g<-tol and y==0) or abs(g)<=tol
    return okx and oky
def br_ok(fv,x,tol=1e-12): return (fv>tol and x>=1-1e-15) or (fv<-tol and x<=1e-15) or abs(fv)<=tol
def perfect(A,B,x,y):
    # exists interior (xk,yk)->(x,y) with x BR to yk and y BR to xk: check along 8 interior approach directions with small steps
    for sx in [1,-1]:
        for sy in [1,-1]:
            ok=True
            for e in [1e-3,1e-4,1e-5]:
                xk=min(max(x+sx*e,e/2),1-e/2); yk=min(max(y+sy*e,e/2),1-e/2)
                if not (br_ok(f_row(A,yk),x) and br_ok(g_col(B,xk),y)): ok=False;break
            if ok: return True
    return False
def constrained_ok(A,B,x,y,l1,u1,l2,u2,tol=1e-12):
    f=f_row(A,y); g=g_col(B,x)
    okx=(f>tol and abs(x-u1)<1e-12) or (f<-tol and abs(x-l1)<1e-12) or abs(f)<=tol
    oky=(g>tol and abs(y-u2)<1e-12) or (g<-tol and abs(y-l2)<1e-12) or abs(g)<=tol
    return okx and oky
nper=0; fails=0
grid=[i/20 for i in range(21)]
for _ in range(400):
    A=rng.integers(-1,2,(2,2)).astype(float); B=rng.integers(-1,2,(2,2)).astype(float)
    for x in grid:
        for y in grid:
            if not is_ne(A,B,x,y) or not perfect(A,B,x,y): continue
            nper+=1
            for _k in range(30):
                d=rng.uniform(0,0.01); t1=rng.dirichlet([1,1]); t2=rng.dirichlet([1,1])
                if rng.random()<0.3: t1=np.array([1.,0.]) if rng.random()<.5 else np.array([0.,1.])
                l1,u1=d*t1[0],1-d*t1[1]; l2,u2=d*t2[0],1-d*t2[1]
                xe=min(u1,max(l1,x)); ye=min(u2,max(l2,y))
                if not constrained_ok(A,B,xe,ye,l1,u1,l2,u2): fails+=1
print('2x2: perfect equilibria tested',nper,'(400 random degenerate games, grid 1/20); clamp-section failures',fails)
# (b) 2x3 example: perturbation claims and rank numbers (exact)
A=np.array([[0,1,-1],[0,0,0]]);B=np.array([[0,-1,-1],[0,-1,-1]])
d=F(1,100)
for beta,exp in [((d/4,d/2,d/4),1-d/2),((d/4,d/4,d/2),d/2)]:
    qL=1-beta[1]-beta[2]; q=(qL,beta[1],beta[2]); diff=sum(F(int(A[0,j]-A[1,j]))*q[j] for j in range(3))
    pU=1-d/2 if diff>0 else d/2
    print('2x3: beta',[str(b) for b in beta],'row diff',diff,'-> p(U)',pU,'expected',exp,pU==exp)
MA=np.array([[0],[1]]);NA=np.array([[1,-1],[1,1]])
print('2x3: rank M_A',np.linalg.matrix_rank(MA),'rank [M_A N_A]',np.linalg.matrix_rank(np.c_[MA,NA]))
# (c) penalized mixture for 2x3 forcing: T+ payoffs
tau=np.array([.5,.5,0]); print('T+ payoffs row',A@tau,'col',B@tau-0.25,'; T- payoffs row',A@np.array([.5,0,.5]),'col',B@np.array([.5,0,.5])-0.25)
# (d) dominant-column forcing inequality on random games
worst=1e9
for _ in range(2000):
    n=rng.integers(2,7); Bm=rng.normal(size=(2,n)); Bm[:,0]=Bm[:,1:].max(1)+rng.uniform(0.01,2,2)
    gam=min(Bm[i,0]-Bm[i,j] for i in range(2) for j in range(1,n)); M=max(Bm[i,0]-Bm[i,j] for i in range(2) for j in range(1,n))
    eps=gam/(4*M); c=gam/4; h=rng.integers(1,n)
    Bt=(1-eps)*Bm[:,0]+eps*Bm[:,h]-c
    worst=min(worst,min((Bt[i]-Bm[i,j])/gam for i in range(2) for j in range(1,n)), min((Bm[i,0]-Bt[i]) for i in range(2))/gam*1e9)
print('dominant column: min (Bbar_t - B_ij)/gamma over 2000 random games =',round(worst,6),'(claim >= 1/2)')
# (e) calibrated extension bounds on random balanced data
worst_lo=1e9; worst_hi=-1e9
for _ in range(2000):
    m=rng.integers(2,6); n=rng.integers(2,6); k=rng.integers(1,5)
    A=rng.normal(size=(m,n)); Bm=rng.normal(size=(m,n)); Bm[:,0]=Bm[:,1:].max(1)+rng.uniform(.01,2,m)
    taus=rng.dirichlet(np.ones(n),k).T; C=A@taus; I=list(range(m)); r=rng.dirichlet(np.ones(m))
    gam=min(Bm[i,0]-Bm[i,l] for i in range(m) for l in range(1,n)); a=r@C
    Dr=max(1,np.abs(a[None,:]-C).max()); c=gam/2; kap=gam/(8*Dr)
    Bn=Bm[:,[0]]-c+kap*(a[None,:]-C)
    gap=(Bm[:,[0]]-Bn)/gam; worst_lo=min(worst_lo,gap.min()); worst_hi=max(worst_hi,gap.max())
print('calibrated extension: (B_i0 - Bbar_it)/gamma in [%.4f, %.4f] (claim [0.375, 0.625])'%(worst_lo,worst_hi))
# (f) d=3 numeric target, exact
r=[F(1,2),F(1,3),F(1,6)]
vals=[[F(-1,2)+F(1,8)*(r[j]-(1 if i==j else 0)) for i in range(3)] for j in range(3)]
print('d=3 probe column payoffs:',[[str(v) for v in col] for col in vals])
# fiber argument: for p != r on a grid, no y in simplex satisfies rowbr and colbr (C=Id)
bad=0
for a_ in range(0,13):
    for b_ in range(0,13-a_):
        p=np.array([a_/12,b_/12,1-(a_+b_)/12]); dvec=p-np.array([1/2,1/3,1/6])
        S=np.where(dvec<=dvec.min()+1e-12)[0]
        # need y on S with sum y_j d_j >= 0 ; max over y on S = min d
        if dvec.min()>=-1e-12 and np.abs(dvec).max()>1e-9: bad+=1
print('d=3: grid points p != r admitting a continuation satisfying both conditions:',bad)
