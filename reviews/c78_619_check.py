"""Numerical check of ECON-C78-619-A1 (pairwise Weber-floor protocol).
Random concave increasing utilities U_i(t) = c_i*((t+s_i)^p_i - s_i^p_i) (+ linear part),
run protocol (2) and compare with the weighted Nash maximizer (3) computed independently
via bisection on the common pressure lambda. Also: acceptance at every round, monotone F,
affine invariance of the history, and the order-of-limits example for linear gains."""
import numpy as np
from scipy.optimize import brentq
rng=np.random.default_rng(3)
def make(n):
    P=[]
    for i in range(n):
        p=rng.uniform(0.2,1.0); s=rng.uniform(0,0.5); c=rng.uniform(0.5,3); l=rng.uniform(0,1)
        g=lambda t,p=p,s=s,c=c,l=l: c*((t+s)**p-s**p)+l*t
        dg=lambda t,p=p,s=s,c=c,l=l: c*p*(t+s)**(p-1)+l
        P.append((g,dg))
    return P
def ginv(g,y,X): return 0.0 if y<=0 else brentq(lambda t:g(t)-y,0,X)
def pair(x,i,j,P,k,X):
    c=x[i]+x[j]; gi,dgi=P[i]; gj,dgj=P[j]
    li=ginv(gi,(1-k[i])*gi(x[i]),X); lj=ginv(gj,(1-k[j])*gj(x[j]),X)
    lo,hi=li,c-lj
    D=lambda z: dgi(z)/(k[i]*gi(z))-dgj(c-z)/(k[j]*gj(c-z))
    if D(lo)<=0: z=lo
    elif D(hi)>=0: z=hi
    else: z=brentq(D,lo,hi,xtol=1e-15)
    y=x.copy(); y[i]=z; y[j]=c-z; return y,(li,lj)
def T(x,P,k,X):
    n=len(x); acc=[]; ys=[]
    for i in range(n):
        for j in range(i+1,n):
            y,_=pair(x,i,j,P,k,X); ys.append(y)
    return np.mean(ys,0)
def nash(P,k,X):
    n=len(P)
    def tot(lam): return sum(brentq(lambda t:P[i][1](t)/(k[i]*P[i][0](t))-lam,1e-14,X*(1-1e-12)) if P[i][1](X*(1-1e-12))/(k[i]*P[i][0](X*(1-1e-12)))<lam else X for i in range(n))-X
    lam=brentq(tot,1e-9,1e9)
    return np.array([brentq(lambda t:P[i][1](t)/(k[i]*P[i][0](t))-lam,1e-14,X) for i in range(n)])
F=lambda x,P,k: sum(np.log(P[i][0](x[i]))/k[i] for i in range(len(x)))
worst=0; mono=True; accept=True
for trial in range(20):
    n=int(rng.integers(3,6)); X=rng.uniform(0.5,3); k=rng.uniform(0.05,0.9,n); P=make(n)
    x=np.full(n,X/n); f=F(x,P,k)
    for t in range(3000):
        xn=T(x,P,k,X)
        for i in range(n):
            g=P[i][0]; accept&= g(xn[i])>=(1-k[i])*g(x[i])-1e-12
        fn=F(xn,P,k); mono&= fn>=f-1e-12; f=fn
        if np.abs(xn-x).max()<1e-13: x=xn; break
        x=xn
    xs=nash(P,k,X); worst=max(worst,np.abs(x-xs).max())
print("1. 20 random games (n=3..5): max |protocol limit - weighted Nash maximizer| =",worst)
print("   all proposals accepted:",bool(accept),"; F nondecreasing:",bool(mono))
# affine invariance of the history
n=4; X=2.0; k=rng.uniform(0.1,0.8,n); P=make(n); al=rng.uniform(0.1,10,n)
P2=[(lambda t,g=g,a=a:a*g(t),lambda t,dg=dg,a=a:a*dg(t)) for (g,dg),a in zip(P,al)]
x=np.full(n,X/n); y=x.copy(); dev=0
for t in range(50): x=T(x,P,k,X); y=T(y,P2,k,X); dev=max(dev,np.abs(x-y).max())
print("2. affine rescaling of gains: max history difference over 50 rounds =",dev)
# order of limits, linear gains
n=3; X=1.0; a=np.array([1.,2.,5.]); th=np.array([1.,2.,4.]); om=(1/th)/(1/th).sum()
P=[(lambda t,a=a_:a*t,lambda t,a=a_:a+0*t) for a_ in a]
for eps in (0.2,0.02,0.002):
    k=eps*th; x=np.full(n,X/n); x10=None
    for t in range(200000):
        xn=T(x,P,k,X)
        if t==9: x10=xn.copy()
        if np.abs(xn-x).max()<1e-13: x=xn;break
        x=xn
    print(f"3. linear gains eps={eps}: |x^10 - x^0|_inf={np.abs(x10-X/n).max():.4g} (bound 10*eps*theta_max*X={10*eps*th.max()*X:.3g}); long-run limit {np.round(x,6)} vs X*omega {np.round(X*om,6)}")
