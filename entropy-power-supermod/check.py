"""Madiman supermodularity counterexample with iid Unif[0,1]:
D = N(U1+U2+U3) + N(U2) - N(U1+U2) - N(U2+U3), N = exp(2h).
(1) closed-form entropies vs direct quadrature of the Irwin-Hall densities (50 digits);
(2) sign of D with mpmath interval arithmetic;
(3) Gaussian smoothing X_i = U_i + s G_i: D(s) by quadrature for several s."""
from mpmath import mp, mpf, quad, log, exp, sqrt, iv, e as E, npdf, ncdf
mp.dps=50
f2=lambda x: x if x<1 else 2-x
def f3(x):
    if x<1: return x**2/2
    if x<2: return (-2*x**2+6*x-3)/2
    return (3-x)**2/2
H=lambda f,pts: -quad(lambda x: f(x)*log(f(x)) if f(x)>0 else 0, pts)
h2=H(f2,[0,1,2]); h3=H(f3,[0,1,2,3])
h3c=mpf(7)/6+log(2)-sqrt(3)/2*log(2+sqrt(3))
print("h(U1+U2) quad =",mp.nstr(h2,30)," closed 1/2")
print("h(U1+U2+U3) quad =",mp.nstr(h3,30)," closed =",mp.nstr(h3c,30))
D=exp(2*h3c)+1-2*exp(1)
print("D =",mp.nstr(D,30))
iv.dps=40
Div=4*iv.exp(iv.mpf(7)/3)*iv.exp(-iv.sqrt(3)*iv.log(2+iv.sqrt(3)))+1-2*iv.exp(1)
print("interval D =",Div," strictly negative:",Div.b<0)
# closed form identity exp(2 h3c) = 4 e^{7/3} (2+sqrt3)^{-sqrt3}
print("identity check:",mp.nstr(exp(2*h3c)-4*exp(mpf(7)/3)*(2+sqrt(3))**(-sqrt(3)),5))
# smoothing
mp.dps=20
def smooth_density(base,lo,hi,s):
    # density of S + s G where S has piecewise density base on [lo,hi]
    def g(y):
        return quad(lambda x: base(x)*npdf(y-x,0,s), list(range(lo,hi+1)))
    return g
def ent(g,lo,hi,s):
    a=lo-12*s; b=hi+12*s
    pts=[a]+list(range(lo,hi+1))+[b]
    return -quad(lambda y: (lambda v: v*log(v) if v>0 else 0)(g(y)), pts)
u=lambda x: 1
for s in (mpf('0.02'),mpf('0.05'),mpf('0.1')):
    # X_i = U_i + s G_i; sums of k terms: base Irwin-Hall, noise s*sqrt(k)
    h1=ent(smooth_density(u,0,1,s),0,1,s)
    h2s=ent(smooth_density(f2,0,2,s*sqrt(2)),0,2,s*sqrt(2))
    h3s=ent(smooth_density(f3,0,3,s*sqrt(3)),0,3,s*sqrt(3))
    Ds=exp(2*h3s)+exp(2*h1)-2*exp(2*h2s)
    print(f"sigma={s}: D = {mp.nstr(Ds,8)}")
