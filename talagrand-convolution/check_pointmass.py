# Check Shaposhnikov's Thm 3.3 bound on the point-mass and Hamming-ball families, exactly.
import math
from mpmath import mp, mpf, binomial, log, sqrt
mp.dps=40
worst=0
for rho in [0.1,0.3,0.5,0.7,0.9,0.97]:
    C=math.sqrt((1+rho)/(1-rho))
    for n in [1,2,3,5,10,20,50,100,200,500,1000,2000]:
        # f = 2^n delta_z : T f(x) = (1+rho)^(n-k)(1-rho)^k, k=dist(x,z) ~ Bin(n,1/2)
        vals=[( (n-k)*math.log1p(rho)+k*math.log1p(-rho), k) for k in range(n+1)]
        # tail mu(Tf > eta) at eta just below each attained value
        cum=mpf(0)
        for lv,k in vals:  # increasing k => decreasing value
            cum+=binomial(n,k)/mpf(2)**n
            eta=lv  # log eta (take eta slightly below value: sup over eta<value of eta*sqrt(log eta)*mu equals value limit)
            if eta<=1: continue  # log eta>1 region handled; for 1<eta<e Markov
            r=cum*mp.e**eta*sqrt(eta)/C
            worst=max(worst,float(r))
print('max ratio mu*eta*sqrt(log eta)/C over point masses =',worst)
