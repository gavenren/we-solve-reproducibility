"""Probe: does any 2D ellipsoid exceed sqrt(2/pi)? High-precision mpmath quadrature on a grid of (s, R, a)."""
from mpmath import mp, mpf, quad, exp, pi, sqrt, cos, sin
mp.dps=30
K=sqrt(2/pi)
def P2(b0,b1,a0=0,a1=0):
    f=lambda t: exp(-((a0+b0*cos(t))**2+(a1+b1*sin(t))**2)/2)/(2*pi)*b0*b1*sqrt((cos(t)/b0)**2+(sin(t)/b1)**2)
    return quad(f,[0,pi/2,pi,3*pi/2,2*pi])
best=(-1,None)
for s in ('0.3','0.1','0.03','0.01','0.003'):
    for R in ('1','2','3','5','10','30'):
        v=P2(mpf(s),mpf(R)); best=max(best,(v-K,(s,R)))
        print(s,R,mp.nstr(v-K,8))
print("max excess P-sqrt(2/pi):",mp.nstr(best[0],8),best[1])
