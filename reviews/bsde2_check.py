"""Checks for ECON-C65-29-A3 (quadratic BSDE nonuniqueness, rev_10c2f556...): symbolic identities and
numerical checks of the generator bounds."""
import sympy as sp, random, math
x,a=sp.symbols('x a',positive=True); X=sp.symbols('X',real=True)
# exit probability at +a for BM with drift -1 started at 0: harmonic h with h''/2 - h' = 0
h=(sp.exp(2*(X+a))-1)/(sp.exp(4*a)-1)
assert sp.simplify(sp.diff(h,X,2)/2-sp.diff(h,X))==0 and sp.simplify(h.subs(X,-a))==0 and sp.simplify(h.subs(X,a)-1)==0
assert sp.simplify(h.subs(X,0)-1/(1+sp.exp(2*a)))==0
# F_n properties
F=(1-sp.exp(-2*(X+a)))/(1-sp.exp(-4*a))
assert sp.simplify(sp.diff(F,X,2)+2*sp.diff(F,X))==0
assert sp.simplify(F.subs(X,-a))==0 and sp.simplify(F.subs(X,a)-1)==0
assert sp.simplify(F.subs(X,0)-1/(1+sp.exp(-2*a)))==0
Fp_max=sp.diff(F,X).subs(X,-a).subs(a,sp.log(2))
assert sp.nsimplify(sp.simplify(Fp_max))==sp.Rational(32,15)
assert sp.Rational(1,16)*sp.Rational(32,15)==sp.Rational(2,15)
print("exit probability 1/(1+e^{2a}); F(-a)=0,F(a)=1,F''=-2F',F(0)=1/(1+e^{-2a}); max F' = 32/15 at a=log 2; eta*32/15=2/15: OK")
# generator
G=lambda u: 2*max(0.0,1-abs(u-1.5))
def g(z,q,s): return (s*q*q*G(z/q)+G(-z)) if q>0 else G(-z)
random.seed(5); worst=0
for _ in range(200000):
    q=10**random.uniform(-3,3)*(random.random()<0.9); s=random.choice([1,-1])
    z=random.uniform(-3,3)*(q if q>0 else 1)*random.choice([1,1,10]); zz=z+random.uniform(-1,1)*random.choice([1e-3,1,abs(z)+1])
    assert abs(g(z,q,s))<=z*z+1e-12
    lhs=abs(g(z,q,s)-g(zz,q,s)); rhs=4*(1+abs(z)+abs(zz))*abs(z-zz)
    assert lhs<=rhs*(1+1e-12)+1e-12, (z,zz,q,s)
    if q>0:
        K=random.uniform(-2/15,2/15)*q; c=random.random(); Z=q+c*K
        val=g(Z,q,s); want=s*q*q+2*c*s*q*K
        worst=max(worst,abs(val-want)/max(1,abs(want)))
assert g(0,1,1)==0 and worst<1e-9
print("generator: |g|<=z^2, Lipschitz bound with constant 4 (200000 random pairs), g(Z^c)=sigma q^2+2c sigma q K: OK")
# tail bound prod_{j<n} p_j^2 <= 1/(n!)^4 and energy/maximum series finite
for n in range(1,15):
    P=1.0
    for j in range(1,n): P*= (1/(1+(j+1)**2))**2
    assert P<=1/math.factorial(n)**4*(1+1e-12)
print("tail bound P(N>=n)<=1/(n!)^4 for n<=14: OK")
