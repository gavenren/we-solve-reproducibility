"""Checks for the boundary example in ECON-C73-15-A3 (h = x^2+y^2+y^2/sqrt(x))."""
import sympy as sp, numpy as np
x,y,t,a,b,th=sp.symbols('x y t a b theta',positive=True)
h=x**2+y**2+y**2/sp.sqrt(x)
f=y**2/sp.sqrt(x); Hs=sp.hessian(f,(x,y))
print("det Hess(y^2/sqrt x) =",sp.simplify(Hs.det())," diag:",[sp.simplify(Hs[0,0]),sp.simplify(Hs[1,1])])
print("h(tx,ty) - t h(x,y) =",sp.factor(sp.simplify(h.subs({x:t*x,y:t*y},simultaneous=True)-t*h)),"(<=0 for 0<=t<=1)")
print("ray quotient h(th a, th b)/th =",sp.simplify(h.subs({x:th*a,y:th*b},simultaneous=True)/th)," -> limit",sp.limit(h.subs({x:th*a,y:th*b},simultaneous=True)/th,th,0,'+'))
print("h(r^4,r) =",sp.simplify(h.subs({x:sp.Symbol('r')**4,y:sp.Symbol('r')})))
g=[sp.diff(h,x).subs({x:sp.Rational(1,16),y:sp.Rational(1,4)}),sp.diff(h,y).subs({x:sp.Rational(1,16),y:sp.Rational(1,4)})]
print("gradient rep at (1/16,1/4):",g,"; score with v=(7/8,-7/2,0):",[g[0]+sp.Rational(7,8),g[1]-sp.Rational(7,2),0])
# maximize <(-1,-1,0),p> - h over simplex numerically
X,Y=np.meshgrid(np.linspace(1e-9,1,2001),np.linspace(0,1,2001)); M=(X+Y<=1)
obj=-X-Y-(X**2+Y**2+Y**2/np.sqrt(X)); obj[~M]=-np.inf
print("max over grid of -x-y-h:",obj.max()," (vertex value 0 since h(0,0)=0)")
obj2=7*X/8-7*Y/2-(X**2+Y**2+Y**2/np.sqrt(X)); obj2[~M]=-np.inf
i=np.unravel_index(obj2.argmax(),obj2.shape); print("second step argmax ~",(round(X[i],4),round(Y[i],4)),"claimed (7/16,0) =",7/16)
