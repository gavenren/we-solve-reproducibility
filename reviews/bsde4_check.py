"""Checks for ECON-C65-33-A3 (no class-(D) solution for g(z)=|z|/sqrt(log(e+|z|)), rev_8baa211e...).
(1) symbolic Ito computation for u=A*Phi(w); (2) 0<=h'<=1; (3) the normal bound;
(4) exact backward recursion for N up to 10^6: log u_0^N vs the divergence bound, and log(e+L_k)<=5k."""
import sympy as sp, math
from statistics import NormalDist
# (1) Ito for Phi(w), w=(x+q(tk-t))/sqrt(delta+tk-t), x Brownian
x,t,q,tk,dl=sp.symbols('x t q t_k delta',real=True)
s=dl+tk-t; w=(x+q*(tk-t))/sp.sqrt(s)
Phi=lambda v:(1+sp.erf(v/sp.sqrt(2)))/2; f=Phi(w)
drift=sp.diff(f,t)+sp.diff(f,x,2)/2; vol=sp.diff(f,x)
assert sp.simplify(drift+q*vol)==0
print("(1) d Phi(w) = vol dB - q*vol dt with vol = phi(w)/sqrt(delta+t_k-t) >= 0: OK")
# (2) h(r)=r/sqrt(log(e+r)) has 0<=h'<=1
r=sp.symbols('r',positive=True); hp=sp.diff(r/sp.sqrt(sp.log(sp.E+r)),r)
for rv in [1e-9,1e-3,0.5,1,3,10,1e2,1e4,1e8,1e15]:
    v=float(hp.subs(r,rv)); assert 0<=v<=1
print("(2) 0<=h'(r)<=1 at sample points (and by the closed form): OK")
nd=NormalDist(); phi1=nd.pdf(1)
# (3) phi(1) x <= log(2 Phi(x)) <= sqrt(2/pi) x on [0,1]
for i in range(1,1001):
    xv=i/1000; L=math.log(2*nd.cdf(xv)); assert phi1*xv<=L+1e-15 and L<=math.sqrt(2/math.pi)*xv+1e-15
print("(3) normal bound on [0,1]: OK")
# (4) backward recursion
def run(N,S=1/(2*math.pi)):
    H=sum(1/k for k in range(1,N+1)); a=math.log(1/(2*math.pi*S))
    logsum_p=0.0  # sum_{j>k} log p_j
    logu0=0.0; maxratio=0.0
    for k in range(N,0,-1):
        d=S/(k*H); logD=-0.5*math.log(2*math.pi*d)
        logL=N*math.log(2)+logD+logsum_p
        logeL=logL+math.log1p(math.exp(1-logL)) if logL>1 else math.log(math.e+math.exp(logL))
        qk=logeL**-0.5; pk=nd.cdf(qk*math.sqrt(d)/math.sqrt(2))
        assert logL>=k*math.log(2)-1e-9                 # L_k >= 2^k
        if k>=math.ceil(H) and H>=max(8,a): maxratio=max(maxratio,logeL/(5*k))
        logsum_p+=math.log(pk); logu0+=math.log(2*pk)
    bound=phi1/(2*math.sqrt(10))*math.sqrt(S*H)
    return H,logu0,bound,maxratio
for N in [2000,10**4,10**5,10**6]:
    H,lu,b,mr=run(N)
    assert lu>=b and mr<=1
    print(f"(4) N={N}: H_N={H:.3f}, log u0={lu:.4f} >= bound {b:.4f}; max log(e+L_k)/(5k) = {mr:.3f} <= 1")
print("all checks passed")
