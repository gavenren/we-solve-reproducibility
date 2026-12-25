# ECON-D73-385-A1 checks
import numpy as np, itertools
rng=np.random.default_rng(385)
def choice(r,s,d,lam):
    u=r-s*d; k=np.argmax(u); return (None,0.0) if u[k]<=0 else (k,lam[k])
r=np.array([4.,3.]);s=np.array([10.,10.]);lam=np.array([1.,3.])
print('no audit',choice(r,s,np.zeros(2),lam),' d1=0.2',choice(r,s,np.array([.2,0]),lam),' d=(.4,.3)',choice(r,s,np.array([.4,.3]),lam))
# strictness under perturbation of rents/sanctions by up to 1%
ok=all(choice(r*(1+rng.uniform(-.01,.01,2)),s*(1+rng.uniform(-.01,.01,2)),np.array([.2,0]),lam)[0]==1 for _ in range(1000));print('switch robust to 1% perturbations:',ok)
# deterrence threshold: LP min sum d s.t. d>=r/s, d<=1 ; compare brute force on grid for random small cases
bad=0
for _ in range(300):
    K=rng.integers(1,4); rr=rng.uniform(0,1,K); ss=rng.uniform(0.5,2,K); B=rng.uniform(0,2)
    feas_formula=(rr/ss<=1).all() and (rr/ss).sum()<=B
    g=np.linspace(0,1,41); feas_grid=any(np.sum(dd)<=B+1e-12 and (rr-ss*np.array(dd)<=1e-12).all() for dd in itertools.product(g,repeat=K))
    if feas_grid and not feas_formula: bad+=1
print('deterrence: grid-feasible but formula-infeasible cases:',bad)
print('detected rates',0.4*0.2,0.2*0.8)
# sharp incidence bounds vs brute force over (f,s) grid
bad=0;n=0
for _ in range(3000):
    fL,fU,sL,sU=np.sort(rng.uniform(0,1,4)); 
    if fU>=sL: continue
    d=rng.uniform(fL,sU); n+=1
    cL=max(0,(d-fU)/(sU-fU)); cU=min(1,(d-fL)/(sL-fL))
    F,S=np.meshgrid(np.linspace(fL,fU,301),np.linspace(sL,sU,301)); C=(d-F)/(S-F); m=(C>=0)&(C<=1)
    lo,hi=C[m].min(),C[m].max()
    bad+= lo<cL-1e-9 or hi>cU+1e-9            # validity: no grid point outside [cL,cU]
    f=min(max(d,fL),fU); s=min(max(d,sL),sU)   # attainment at the stated endpoint choices
    bad+= abs((d-f)/(sU-f)-cL)>1e-12 or abs((d-fL)/(s-fL)-cU)>1e-12
print('incidence bounds: %d cases, validity or attainment failures: %d'%(n,bad))
# dynamic formula
A=rng.uniform(0,1,(4,4));A/=A.sum(0)*1.3;b=rng.uniform(0,1,4);x=rng.uniform(0,1,4);x0=x.copy()
for t in range(60): x=A@x+b
xT=np.linalg.matrix_power(A,60)@x0+sum(np.linalg.matrix_power(A,s)@b for s in range(60))
print('x_T formula err %.1e, x_inf err %.1e'%(abs(x-xT).max(),abs(np.linalg.solve(np.eye(4)-A,b)-x).max()))
