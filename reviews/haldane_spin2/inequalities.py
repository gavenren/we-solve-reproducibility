from fractions import Fraction as Fr
from math import sqrt
F=lambda u: 1-(1/u-1)**2/2
print("F(9/16) =",F(Fr(9,16)), F(Fr(9,16))<Fr(3,4))
x=(Fr(33,50))**2/Fr(3,4); print("(33/50)^2/(3/4) =",x,float(x),"< 2-sqrt2 =",2-sqrt(2), x*x-4*x+2>0 and x<2)  # x<2-sqrt2 iff x^2-4x+2>0 for x<2
print("F(2-sqrt2) =",F(2-sqrt(2)))
# max of x^(2/25)/(1+3x)^2 at 1/72; compare (24/25)^2*72^(-2/25) < 33/50 via 25th powers
lhs=(Fr(24,25)**2)**25 / Fr(72)**2; rhs=Fr(33,50)**25
print("(24/25)^50/72^2 < (33/50)^25:", lhs<rhs, float((24/25)**2*72**(-2/25)))
import numpy as np
xs=np.linspace(1e-6,1,2000001); f=xs**(2/25)/(1+3*xs)**2; print("argmax",xs[f.argmax()],1/72)
# three-site minima
for r in range(5):
    J=abs(r-2); print(r,(J*(J+1)-6-r*(r+1))/2)
E={4:-20.0,6:-29.16469320,8:-38.52186914,10:-47.94844574}
for n in (4,6,8):
    print(n,"delta >=",2*n/(n+2)*E[n+2]-2*E[n],"> 2/15=",2/15)
