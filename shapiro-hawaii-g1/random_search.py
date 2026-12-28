import numpy as np, sympy as sp
from fractions import Fraction
x=sp.symbols('x')
rng=np.random.default_rng(2)
def exact(roots_r, pairs):
    p=sp.Integer(1)
    for r in roots_r: p*= (x-r)
    for a,b in pairs: p*= ((x-a)**2+b**2)
    p=sp.Poly(sp.expand(p),x); k=p.degree()
    Q=sp.Poly((k-1)*p.diff(x)**2-k*p*p.diff(x).diff(x),x)
    return k, 2*len(pairs), sp.Poly(Q,x).count_roots(), p, Q
found=0
for t in range(400000):
    k=int(rng.integers(4,11)); m=int(rng.integers(1,k//2+1))
    rr=[sp.Rational(int(v),4) for v in rng.integers(-12,13,k-2*m)]
    if len(set(rr))<len(rr): continue
    pr=[(sp.Rational(int(rng.integers(-12,13)),4), sp.Rational(int(rng.integers(1,13)),4)) for _ in range(m)]
    # numeric screen
    roots=[float(r) for r in rr]+sum([[float(a)+1j*float(b),float(a)-1j*float(b)] for a,b in pr],[])
    p=np.poly1d(np.real(np.poly(roots)))
    Q=(k-1)*p.deriv()**2-k*p*p.deriv(2)
    nreal=sum(abs(z.imag)<1e-6 for z in Q.r)
    if nreal>2*m:
        kk,nr,rq,P,QQ=exact(rr,pr)
        if rq>nr:
            print("FOUND k=%d nonreal(p)=%d realzeros(Q)=%d"%(kk,nr,rq), rr, pr); found+=1
            if found>=5: break
print("done",t)
