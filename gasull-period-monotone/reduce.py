"""Reduction: T(lam) = 2 int_0^{pi/2} E(lam sin phi) dphi with E(x) = G(y+) + G(y-), G(y) = (1+s) y/(y+s),
where 0<y+<1<y- solve f(y) = y^{-sig}(1-y) = +x and -x resp., sig = s/(1+s), s = 1/a = k/(2n+k).
E'(x) = (1+s) s [phi(y-) - phi(y+)], phi(y) = (1+s) y^{1+sig}/(y+s)^3.  T is decreasing if phi(y-) < phi(y+) for every x>0.
This script (1) checks the reduction against the direct first-integral quadrature, (2) scans the sign of phi(y-)-phi(y+)."""
import mpmath as mp
mp.mp.dps=30
def ypm(x,s):
    sig=s/(1+s); f=lambda y: y**(-sig)*(1-y)
    yp=mp.findroot(lambda y: f(y)-x,(mp.mpf(10)**-60,mp.mpf(1)),solver='anderson') if x>0 else mp.mpf(1)
    ym=mp.findroot(lambda y: f(y)+x,(mp.mpf(1),2+x**(1+s)*4),solver='anderson') if x>0 else mp.mpf(1)
    return yp,ym
def bis(fun,lo,hi):
    for _ in range(200):
        m=(lo+hi)/2
        if fun(lo)*fun(m)<=0: hi=m
        else: lo=m
    return (lo+hi)/2
def ypm(x,s):
    sig=s/(1+s); f=lambda y: y**(-sig)*(1-y)
    yp=bis(lambda y: f(y)-x, mp.mpf(10)**-200, mp.mpf(1))
    hi=mp.mpf(2)
    while f(hi)+x>0: hi*=2
    ym=bis(lambda y: f(y)+x, mp.mpf(1), hi)
    return yp,ym
G=lambda y,s:(1+s)*y/(y+s)
phi=lambda y,s:(1+s)*y**(1+s/(1+s))/(y+s)**3
def E(x,s):
    yp,ym=ypm(x,s); return G(yp,s)+G(ym,s)
def T(lam,s): return 2*mp.quad(lambda p: E(lam*mp.sin(p),s),[0,mp.pi/4,mp.pi/2])
if __name__=="__main__":
    s=mp.mpf(1)/2; eps=mp.mpf(2); lam=(1+s)/s*eps
    print("reduction T(eps=2, a=2) =",mp.nstr(T(lam,s),15),"(compare precise.py-style first-integral quadrature)")
    worst=[]
    for s in [mp.mpf(j)/40 for j in range(1,40)]:
        m=mp.inf
        for e in range(-30,61):
            x=mp.mpf(10)**(mp.mpf(e)/10)
            yp,ym=ypm(x,s); r=phi(ym,s)/phi(yp,s)
            m=min(m,1-r)
        worst.append((s,m))
    print("min over x in [1e-3,1e6] of 1 - phi(y-)/phi(y+), per s:")
    for s,m in worst: print(f"  s={float(s):.3f}: {mp.nstr(m,6)}")
