# Length of the extremal lemniscate {|z^n - 1| = 1}: closed form 2^(1/n) B(1/2, 1/(2n)) (Zhang 2611.12830 Thm 1.3)
# checked against direct arclength quadrature, and its asymptotics L_n - 2n -> 4 log 2 (not 0).
from mpmath import mp, mpf, beta, quad, cos, sin, sqrt, pi, log, euler, diff
mp.dps = 30
def closed(n): return mpf(2)**(mpf(1)/n) * beta(mpf(1)/2, mpf(1)/(2*n))
def direct(n):
    # polar form: |z^n - 1| = 1  <=>  r^n = 2 cos(n t); n petals, each over |t| < pi/(2n)
    r = lambda t: (2*cos(n*t))**(mpf(1)/n)
    dr = lambda t: -(2*cos(n*t))**(mpf(1)/n - 1) * 2*sin(n*t)      # d/dt r = (1/n)(2cos nt)^(1/n-1) * (-2n sin nt)
    a = pi/(2*n)
    # substitute t = a sin(s)... use tanh-sinh quadrature, which handles the endpoint singularities
    polar = n * quad(lambda t: sqrt(r(t)**2 + dr(t)**2), [-a, 0, a])
    # same curve parametrized by r on each half petal: ds/dr = 2/sqrt(4 - r^(2n)) (only an integrable 1/sqrt endpoint singularity)
    byr = 2*n * quad(lambda x: 2/sqrt(4 - x**(2*n)), [0, mpf(2)**(mpf(1)/n)])
    return mp.re(byr)
print(" n   closed form L_n                 quadrature in r                   L_n - 2n")
for n in [1, 2, 3, 4, 5, 6, 8, 10]:
    c = closed(n); d = direct(n)
    print("%2d  %s  %s  %s" % (n, mp.nstr(c, 20), mp.nstr(d, 20), mp.nstr(c - 2*n, 12)))
print("\n  n        L_n - 2n")
for n in [10, 100, 1000, 10**4, 10**6]:
    print("%8d  %s" % (n, mp.nstr(closed(n) - 2*n, 15)))
print("4 log 2 =", mp.nstr(4*log(2), 15))
