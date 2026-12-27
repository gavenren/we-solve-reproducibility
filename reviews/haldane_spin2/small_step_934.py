# Check the four terminal small-step options in the table of Section 5 of We-Solve issue #934.
from mpmath import mp, mpf, log
mp.dps = 50
J = mpf('1.001')
opts = [(9,6,'1/5','53/50','27/25','519/500','201/200'),
        (10,6,'1/5','51/50','13/20','107/100','201/200'),
        (9,6,'2/5','97/100','17/20','563/500','101/100'),
        (9,6,'3/10','51/50','19/20','1077/1000','503/500')]
F = lambda s: mpf(s.split('/')[0]) / mpf(s.split('/')[1])
for k,l,U,a0,b0,hT,hS in opts:
    U,a0,b0,hT,hS = map(F,(U,a0,b0,hT,hS))
    M = max(a0*U**k*(1+hT/1000), b0*U**l*(1+hS/1000))
    LM = 2*(3-M)/((1+M)*(3+M**2))
    CT = 2 + b0**2/(3*a0)*U**(2*l-k)*(1+2*log(3/b0)+2*l*log(1/U))
    CS = 2 + a0**2/(3*b0)*U**(2*k-l)*(1+2*log(3/a0)+2*k*log(1/U))
    monoT = (2*l-k)*(1+2*log(3/b0)+2*l*log(1/U)) - 2*l     # derivative bracket at U
    monoS = (2*k-l)*(1+2*log(3/a0)+2*k*log(1/U)) - 2*k
    checks = {'2l>k,2k>l': 2*l>k and 2*k>l, 'a0,b0<3': a0<3 and b0<3, 'M<3': M<3,
              'hT*LM>CT': hT*LM>CT, 'hS*LM>CS': hS*LM>CS,
              'log(3/a0)>J*hT': log(3/a0)>J*hT, 'log(3/b0)>J*hS': log(3/b0)>J*hS,
              'a0(1+hT/1000)<3': a0*(1+hT/1000)<3, 'monoT>=0': monoT>=0, 'monoS>=0': monoS>=0}
    print((k,l,str(U)[:5]), 'all pass' if all(checks.values()) else 'FAIL', {c:v for c,v in checks.items() if not v},
          ' margins: hT*LM-CT=%.4g hS*LM-CS=%.4g log(3/a0)-J*hT=%.4g log(3/b0)-J*hS=%.4g' % (hT*LM-CT, hS*LM-CS, log(3/a0)-J*hT, log(3/b0)-J*hS))
# Symmetric doubling inequality of Section 5: for 0<q<=1/10, (1+q)^-4 >= P(cq), c=11/5, P(v)=(1+v^2/3)/(1+v)^2
import sympy as sp
q = sp.symbols('q', positive=True); c = sp.Rational(11,5)
poly = sp.expand((1+c*q)**2 - (1+q)**4*(1+c**2*q**2/3))      # must be >= 0 on (0,1/10]
g = sp.Poly(sp.cancel(poly/q), q)                             # poly has a factor q
roots = [r for r in sp.Poly(g).nroots() if abs(sp.im(r)) < 1e-30 and 0 < sp.re(r) <= sp.Rational(1,10)]
print('symmetric lemma: poly/q =', g.as_expr(), '| value at 0+:', g.eval(0), '| real roots in (0,1/10]:', roots, '| value at 1/10:', g.eval(sp.Rational(1,10)))
# derivative formula used for L_M
v = sp.symbols('v', positive=True)
print('-dlogP/dv simplifies to', sp.factor(-sp.diff(sp.log((1+v**2/3)/(1+v)**2), v)))
