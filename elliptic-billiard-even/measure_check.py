# Checks numerically that dphi/sqrt(a^2 sin^2 phi + b^2 cos^2 phi - lam) is invariant under the billiard map T on E
# (consecutive vertices of a trajectory tangent to the caustic with parameter lam are equally spaced in that measure).
import numpy as np, importlib.util, sys
spec=importlib.util.spec_from_file_location("ce","/home/user/we-solve-reproducibility/elliptic-billiard-even/check_even.py")
src=open("/home/user/we-solve-reproducibility/elliptic-billiard-even/check_even.py").read().split("for N in (4, 6, 8, 10):")[0]
exec(src)
from scipy.integrate import quad
lam=0.3
g=lambda ph: 1/np.sqrt(a*a*np.sin(ph)**2+b*b*np.cos(ph)**2-lam)
tot=quad(g,0,2*np.pi)[0]
th=lambda P: quad(g,0,np.arctan2(P[1]/b,P[0]/a)%(2*np.pi))[0]/tot
for t0 in (0.1,1.0,2.5):
    P=orbit(lam,np.array([a*np.cos(t0),b*np.sin(t0)]),5)
    print([round((th(P[i+1])-th(P[i]))%1,10) for i in range(5)])
