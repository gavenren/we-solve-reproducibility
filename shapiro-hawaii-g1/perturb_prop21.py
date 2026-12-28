import sympy as sp, random
x=sp.symbols('x'); random.seed(3)
def Q(p):
    p=sp.Poly(p,x); k=p.degree()
    return sp.Poly((k-1)*p.diff(x)**2-k*p*p.diff(x).diff(x),x)
for n in (5,6,7,8):
    best=None
    base=sp.Poly(sp.expand((x-1)**n+(x+1)**n),x)
    for t in range(300):
        eps=sp.Rational(random.choice([1,3,10,30]),1000)
        p=base+sp.Poly(sum(sp.Rational(random.randint(-100,100),100)*eps*x**j for j in range(n)),x)
        if sp.gcd(p,p.diff(x)).degree()>0: continue
        zc=n-len(sp.real_roots(p)); q=Q(p); zr=q.count_roots()
        if best is None or zr-zc>best[0]: best=(zr-zc,zr,zc,eps)
    print(n,"max ZR(Q)-ZC(p) over perturbations:",best)
