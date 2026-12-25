# ECON-F12-381-A1: EV in the quasilinear benchmark with a bump perturbation
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
def bump(x,a=1.2,c=1.8): 
    return np.where((x>a)&(x<c),np.exp(-1/np.clip((x-a)*(c-x),1e-300,None)),0.0)
db=lambda x,h=1e-6:(bump(x+h)-bump(x-h))/(2*h)
xs=np.linspace(1.1,1.9,20001)
# admissible epsilon bound: f>0 and f'<0
f0=np.exp(1-xs); fp0=-np.exp(1-xs)
eb=min((-fp0/np.maximum(abs(db(xs)),1e-300)).min(),(f0/np.maximum(bump(xs),1e-300)).min())
print('admissible |eps| < %.4g for this bump'%eb)
B=quad(bump,1.1,1.9,points=[1.2,1.8])[0]
for eps in [-0.5*eb,0,0.5*eb]:
    f=lambda x: np.exp(1-x)+eps*bump(x)
    x0=brentq(lambda x:f(x)-1,0,5); x1=brentq(lambda x:f(x)-np.exp(-1),0,5)
    u=lambda x: quad(f,0,x,points=[1.2,1.8])[0]
    sv=lambda p,x: u(x)-p*x
    EV=sv(np.exp(-1),x1)-sv(1,x0)
    print('eps=%+.3g demands %.6f %.6f EV %.6f formula %.6f'%(eps,x0,x1,EV,2-3*np.exp(-1)+eps*B))
# check s(p) is a max (global) at those demands by grid
# Marshallian ODE check with Cobb-Douglas: x_i=a_i m/p_i, EV known
a=np.array([.3,.7]);p0=np.array([1.,1.]);p1=np.array([.5,1.]);m0=m1=10.
v=lambda p,m: m*np.prod((a/p)**a); u1=v(p1,m1); EVtrue=u1/np.prod((a/p0)**a)-m0
from scipy.integrate import solve_ivp
P=lambda s:p0+s*(p1-p0)
sol=solve_ivp(lambda s,M:[np.dot(a*M[0]/P(s),p1-p0)],[1,0],[m1],rtol=1e-11,atol=1e-12)
print('ODE EV %.8f vs closed form %.8f'%(sol.y[0,-1]-m0,EVtrue))
