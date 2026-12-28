import sympy as sp, itertools
x=sp.symbols('x')
def Q(p):
    p=sp.Poly(sp.expand(p),x); k=p.degree()
    return sp.Poly((k-1)*p.diff(x)**2-k*p*p.diff(x).diff(x),x)
a=2
base=[(x**2+a**2),(x+a**2),(x-1)]
print("base", sp.factor(Q(sp.Mul(*base)).as_expr()))
res=[]
for e1,e2,e3 in itertools.product([sp.Rational(s,100) for s in (-5,-1,0,1,5)],repeat=3):
    p=(x**2+a**2+e1)*(x+a**2+e2)*(x-1+e3)
    q=Q(p); rr=sp.real_roots(q)
    nd=len(set(rr)); nm=len(rr)
    if nd>2: res.append((e1,e2,e3,nd,nm))
print(res[:10], len(res))
