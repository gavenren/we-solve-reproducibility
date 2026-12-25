"""Checks for ECON-C65-26-A3 (convex BSDE nonuniqueness, rev_2d1e9949...)."""
from fractions import Fraction as Fr
import sympy as sp, random
K=[0]+[2**n for n in range(0,40)]
def g(z): return max(p*z-Fr(p*p,2) for p in K)
# face identity g(beta q)=(beta-1/2)q^2 for q=2^n, beta in [3/4,1] (exact rationals)
for n in range(0,30):
    q=2**n
    for i in range(0,41):
        b=Fr(3,4)+Fr(i,160)
        assert g(b*q)==(b-Fr(1,2))*q*q
# 0<=g<=z^2/2 and convexity on a grid (z up to 2^20)
random.seed(7)
zs=sorted(Fr(random.randint(-10**6,2**20*10**3),10**3) for _ in range(3000))
for z in zs: assert 0<=g(z)<=z*z/2
for z1,z2 in zip(zs,zs[1:]):
    m=(z1+z2)/2; assert g(m)<=(g(z1)+g(z2))/2
assert g(0)==0
print("generator: face identity (n<30, 41 values of beta), 0<=g<=z^2/2 and midpoint convexity on 3000 points: OK")
# Ito bookkeeping under P: dR = q/4 dB - q^2/4 dt, d log D = q dB - q^2/2 dt
q,c=sp.symbols('q c')
dB_coef=1*q - c*q/4; dt_coef=-q**2/2 + c*q**2/4
beta=1-c/4
assert sp.simplify(dB_coef-beta*q)==0 and sp.simplify(-dt_coef-(beta-sp.Rational(1,2))*q**2)==0
# N = exp(-int q dW - A/2) with int q dW = 4(R-1)
R,A=sp.symbols('R A')
assert sp.simplify(-4*(R-1)-A/2-(4-4*R-A/2))==0
# Y^c = log D - cR = (4-c)R - 4 + A/2 ; Y0=-c ; terminal A/2-4
Yc=-(4-4*R-A/2)-c*R
assert sp.expand(Yc-((4-c)*R-4+A/2))==0 and Yc.subs({R:1,A:0})==-c and Yc.subs({R:0})==A/2-4
# energy bound sup x e^{-x/2} = 2/e
x=sp.symbols('x',positive=True); f=x*sp.exp(-x/2); xm=sp.solve(sp.diff(f,x),x)[0]
assert sp.simplify(f.subs(x,xm)-2/sp.E)==0
print("Ito bookkeeping, density identity, Y^c formula, Y0=-c, common terminal value, energy bound 2e^3: OK")
# clock: each dyadic interval contributes 3T/4
T=sp.symbols('T',positive=True); n=sp.symbols('n',integer=True,nonnegative=True)
assert sp.simplify((2**n)**2*(T*(1-4**-(n+1))-T*(1-4**-n))-3*T/4)==0
print("clock increment 3T/4 per interval: OK")
