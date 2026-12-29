"""High-precision check of T(eps) via the first integral (mpmath, adaptive quadrature, 30 digits)."""
import mpmath as mp, sys
mp.mp.dps=30
def w_of(phi,eps,s):
    c=(1+s)/s*eps*mp.sin(phi)
    g=lambda w: w**(s+1)+c*w**s-1
    lo=max(mp.mpf(0),-c); hi=max(mp.mpf(1),1+abs(c))
    for _ in range(120):
        m=(lo+hi)/2
        if g(m)>0: hi=m
        else: lo=m
    return mp.findroot(g,(lo+hi)/2) if c>=0 else mp.findroot(g,(lo+hi)/2)
def T(eps,s):
    f=lambda p: (lambda w: w/(w+eps*mp.sin(p)))(w_of(p,eps,s))
    return mp.quad(f,mp.linspace(0,2*mp.pi,17))
a=mp.mpf(sys.argv[1]); s=1/a
print("a =",a,"limit pi(1+1/a) =",mp.nstr(mp.pi*(1+s),15))
for e in ['1e2','3e2','1e3','3e3','1e4','1e5','1e6']:
    print("eps =",e," T =",mp.nstr(T(mp.mpf(e),s),15),flush=True)
