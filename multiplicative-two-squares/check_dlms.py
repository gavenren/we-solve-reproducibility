# Numerical check of Donoso-Le-Moreira-Sun (arXiv:2309.07249) Theorem A formula
# for a completely multiplicative f with f(p)=1 except finitely many primes.
import numpy as np
from fractions import Fraction
def val(x, p):
    v=np.zeros_like(x)
    y=x.copy()
    while True:
        m=(y%p==0)
        if not m.any(): break
        v[m]+=1; y[m]//=p
    return v
def formula(fp):  # fp: dict prime->f(p), f=1 elsewhere
    f2=fp.get(2,1); r=Fraction(1)/(2-Fraction(f2))
    for p,c in fp.items():
        c=Fraction(c)
        if p%4==1: r*=(Fraction(p-1)/(p-c))**2
        elif p%4==3: r*=Fraction(p*p-1)/(p*p-c*c)
    return r
cases=[{5:-1,3:Fraction(1,2)}, {2:Fraction(1,2),13:0,7:-1}, {2:-1,5:Fraction(1,3),11:Fraction(-1,2)}]
for N in (1000,3000):
    m=np.arange(1,N+1,dtype=np.int64)
    S=(m[:,None]**2+m[None,:]**2).ravel()
    for fp in cases:
        tot=np.ones(S.shape)
        for p,c in fp.items():
            tot*=float(c)**val(S,p) if c!=0 else (val(S,p)==0)
        print(N, {k:str(v) for k,v in fp.items()}, 'avg=%.6f'%tot.mean(), 'formula=%.6f'%float(formula(fp)))
