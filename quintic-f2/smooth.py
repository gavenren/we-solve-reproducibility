"""Smoothness of the Abbott-Kedlaya-Roe quintic over F_2-bar via a Groebner basis over GF(2).
In char 2, Euler gives sum x_i df/dx_i = 5 f = f, so the singular locus is V(df/dx, df/dy, df/dz, df/dw).
X is smooth iff this ideal is irrelevant: every variable has a power in it (checked by reducing x^N etc.)."""
from sympy import symbols, groebner, diff, Poly
x,y,z,w=symbols('x y z w')
f=(x**5+x**3*y*z+x**2*y**2*w+x**2*y*z**2+x**2*z**3+x*z**2*w**2
   +y**5+y**3*z*w+y**2*z*w**2+y*z*w**3+z**5+z**2*w**3+w**5)
J=[diff(f,v) for v in (x,y,z,w)]
G=groebner(J,x,y,z,w,order='grevlex',modulus=2)
print("basis size",len(G.exprs))
for v in (x,y,z,w):
    for N in range(1,40):
        if G.reduce(v**N)[1]==0:
            print(v,"^",N,"in ideal"); break
    else: print(v,"no power <40 in ideal: NOT verified")
