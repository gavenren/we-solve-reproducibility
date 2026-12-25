import numpy as np,json,sys,math
sys.argv=['x','/tmp/metacal',sys.argv[1]]
src=open('/tmp/biochk/ext.py').read().split("fits=json.load")[0]
exec(src)
from scipy.optimize import brentq
def solve_mu(f): return brentq(f,1e-14,1-1e-14,xtol=1e-13)
F=[f for f in json.load(open(sys.argv[2]+'/fits.json')) if f['family']=='dm' and f['fold']==0][0]
b=np.array(F['efficiency'][0]);eta=F['eta'];h=np.array(F['h']);k=F['kappa']
rng=np.random.default_rng(20261225)
for name,p in [('7 equal',np.ones(7)/7),('3 equal',np.r_[1,1,1,0,0,0,0]/3),('singleton',np.r_[0,0,0,0,0,0,1.])]:
    m=mu(b,p,eta,h);cov=0;n=400;mn=0
    for _ in range(n):
        Z=rng.dirichlet(k*m);Y=rng.multinomial(20000,Z)
        I=interval(Y,b,eta,h,k)
        if I is not None and np.all((I[0]<=p+1e-12)&(p<=I[1]+1e-12)): cov+=1
        J=interval(Y,b,eta,h,k,fam='mn')
        if J is not None and np.all((J[0]<=p+1e-12)&(p<=J[1]+1e-12)): mn+=1
    print(name,'DM simultaneous coverage %d/%d, multinomial-only %d/%d'%(cov,n,mn,n))
