# Smale's extremal function f(x) = x - g x^2/(1-g x), gamma(f,0)=g. Take g=1.
# Find the largest r such that Newton from every x0 in (-r,r) converges to 0.
from mpmath import mp, mpf, sqrt
mp.dps=50
f=lambda x: x - x**2/(1-x)
df=lambda x: 1 - (2*x - x**2)/(1-x)**2
def conv(x0, it=200):
    x=mpf(x0)
    for _ in range(it):
        d=df(x)
        if d==0: return False
        x=x-f(x)/d
        if abs(x)<mpf(10)**-40: return True
        if abs(x)>1e6: return False
    return False
import numpy as np
for side in (+1,-1):
    lo,hi=mpf(0),mpf('0.9')
    # scan for first failure on this side
    xs=[mpf(k)/20000 for k in range(1,18000)]
    first=None
    for x in xs:
        if not conv(side*x): first=x; break
    print('side',side,'first failure near',first)
print('1-1/sqrt2 =', 1-1/sqrt(2), ' (3-sqrt7)/2 =', (3-sqrt(7))/2)
# where do starting points between 1/3 and 1/2 go?
for x0 in ('0.30','0.34','0.4','0.45','0.49'):
    x=mpf(x0)
    for _ in range(200):
        x=x-f(x)/df(x)
    print('x0=',x0,'-> limit',mp.nstr(x,12))
# symbolic check of gamma(f,0): Taylor coefficients
import sympy as sp
t=sp.symbols('t'); g=sp.symbols('g',positive=True)
F=t - g*t**2/(1-g*t)
print('Taylor coeffs:', sp.series(F,t,0,7).removeO().as_poly(t).all_coeffs()[::-1])
print('critical point of F:', sp.solve(sp.diff(F,t),t))
