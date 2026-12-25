# ECON-H24-384-A1: minimum-distortion wealth-tax frontier vs numerical optimization
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(384)
def check(b,e,Rbar):
    H=(b/e).sum(); k=(1-np.sqrt(1-4*Rbar/H))/2; t=k/e
    D=lambda t:0.5*(b*e*t**2).sum(); R=lambda t:(b*t-b*e*t**2).sum()
    best=None
    for _ in range(20):
        x0=rng.uniform(0,1,len(b))/(2*e)
        res=minimize(D,x0,method='SLSQP',bounds=[(0,1/(2*ej)) for ej in e],constraints=[{'type':'ineq','fun':lambda t:R(t)-Rbar}],options={'ftol':1e-14,'maxiter':500})
        if R(res.x)>=Rbar-1e-8 and (best is None or res.fun<best.fun): best=res
    return D(t), best.fun, abs(R(t)-Rbar), np.abs(best.x-t).max(), H*k**2/2
worst=0; worstx=0
for _ in range(200):
    J=rng.integers(1,5); b=rng.uniform(10,200,J); e=rng.uniform(0.2,3,J); H=(b/e).sum(); Rbar=rng.uniform(0,0.999)*H/4
    Df,Dn,rerr,xerr,Dk=check(b,e,Rbar)
    worst=max(worst,(Df-Dn)/max(Dn,1e-9)); worstx=max(worstx,xerr)
    assert abs(Df-Dk)<1e-9 and rerr<1e-9
print('200 random instances: max relative excess of formula distortion over SLSQP optimum %.2e (negative = formula better); max policy gap %.2e'%(worst,worstx))
b=np.array([100.,100.]);e=np.array([1.,2.]);t=np.array([.2,.1])
print('example: H',(b/e).sum(),'revenues',b*t-b*e*t**2,'D',0.5*(b*e*t**2).sum(),'EV',-(b*t-b*e*t**2).sum()-0.5*(b*e*t**2).sum())
# EV = -integral of a
from scipy.integrate import quad
bb,ee,tt=50.,1.3,0.3
print('EV by quadrature %.10f vs formula %.10f'%(-quad(lambda s:bb*(1-ee*s),0,tt)[0],-bb*tt+0.5*bb*ee*tt**2))
# infeasibility above H/4: max revenue = H/4
print('max revenue at k=1/2:',(b/e).sum()/4,(b*(0.5/e)-b*e*(0.5/e)**2).sum())
