"""Negative control for smooth.py: a quintic singular at [0:0:0:1] must FAIL (no power of x in the Jacobian ideal)."""
from sympy import symbols, groebner, diff
x,y,z,w=symbols('x y z w')
g=x**2*y**2*w+y**3*z*w+x**5+y**5+z**5+x*z**4   # w^5, w^4 terms absent, linear-in-w part quadratic => singular at e_w
G=groebner([diff(g,v) for v in (x,y,z,w)],x,y,z,w,order='grevlex',modulus=2)
print("control: x^N in ideal for some N<40?", any(G.reduce(x**N)[1]==0 for N in range(1,40)))
