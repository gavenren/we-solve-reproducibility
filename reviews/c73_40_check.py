"""Symbolic checks for ECON-C73-40-A3: (1) traveling-wave periodic MFG family (TW1-TW2);
(2) the r = rho + kappa w transformation in Lemma 'doublezero' (1-D, general coefficients);
(3) the Green identity (G1) integrand (1-D)."""
import sympy as sp
x,t,y=sp.symbols('x t y',real=True); r,c,nu=sp.symbols('r c nu',positive=True)
k=2*sp.pi; s=sp.sqrt(1-r**2)
M=1+r*sp.cos(k*y); Mp=sp.diff(M,y)
p=c*(s/M-1)-nu*Mp/M
f=lambda z: s**2*(c**2+nu**2*k**2)/(2*z**2); lam=(c**2+nu**2*k**2)/2
# v(t,x)=V(x-ct), V'=p ; m=M(x-ct).  v_t=-c p, Dv=p, Delta v=p'
hjb=lam-(-c*p)-nu*sp.diff(p,y)+p**2/2-f(M)
fp=sp.diff(M,y)*(-c)-nu*sp.diff(M,y,2)-sp.diff(M*p,y)
print("HJB residual:",sp.simplify(sp.trigsimp(sp.simplify(hjb))))
print("FP residual:",sp.simplify(fp))
yy=sp.symbols('yy')
for rv in (sp.Rational(1,3),sp.Rational(7,10)):
    print(f"  r={rv}: int 1/M =",sp.N(sp.Integral(1/M.subs(r,rv),(y,0,1)).evalf(30)),"vs 1/s =",sp.N(1/s.subs(r,rv),30),
          "; mean of p (c=1,nu=1):",sp.N(sp.Integral(p.subs({r:rv,c:1,nu:1}),(y,0,1)).evalf(30)))
# (2) transformation
W=sp.Function('w')(t,x); R=sp.Function('rho')(t,x); mb=sp.Function('m')(t,x); b=sp.Function('b')(t,x); a=sp.Function('a')(t,x); cw=sp.Function('c_w')(t)
kap=mb/(2*nu)
wt=-nu*sp.diff(W,x,2)+b*sp.diff(W,x)-a*R-cw          # from Pi[-w_t-nu w_xx+b w_x-a rho]=0
rhot=nu*sp.diff(R,x,2)+sp.diff(b*R+mb*sp.diff(W,x),x)
mbt=nu*sp.diff(mb,x,2)+sp.diff(mb*b,x)
rr=R+kap*W
rt=rhot+sp.diff(kap,t).subs(sp.Derivative(mb,t),mbt)+0  # placeholder replaced below
rt=rhot+(mbt/(2*nu))*W+kap*wt
claimed=nu*sp.diff(rr,x,2)+b*sp.diff(rr,x)+(sp.diff(b,x)-a*kap)*rr+a*kap**2*W-kap*cw
print("r-equation difference:",sp.simplify(sp.expand(rt-claimed)))
claimed_w=nu*(-1)*sp.diff(W,x,2)*(-1)*(-1)  # nu(-Delta)w = -nu w_xx
print("w-equation difference:",sp.simplify(sp.expand(wt-(-nu*sp.diff(W,x,2)+b*sp.diff(W,x)+a*kap*W-a*rr-cw))))
# (3) Green identity integrand: d/dt(w sigma - z rho) + F sigma + z G is an x-derivative
Z=sp.Function('z')(t,x); S=sp.Function('sigma')(t,x); F=sp.Function('F')(t,x); G=sp.Function('G')(t,x); k1,k2=sp.Function('k1')(t),sp.Function('k2')(t)
wt=-nu*sp.diff(W,x,2)+b*sp.diff(W,x)-a*R-F-k1
zt=-nu*sp.diff(Z,x,2)+b*sp.diff(Z,x)-a*S-k2
st=nu*sp.diff(S,x,2)+sp.diff(b*S+mb*sp.diff(Z,x),x)
rt=nu*sp.diff(R,x,2)+sp.diff(b*R+mb*sp.diff(W,x),x)+G
expr=sp.expand(wt*S+W*st-zt*R-Z*rt+F*S+Z*G)
# subtract an explicit flux derivative
flux=nu*(W*sp.diff(S,x)-sp.diff(W,x)*S)+W*(b*S+mb*sp.diff(Z,x))-nu*(sp.diff(Z,x)*R*(-1)*(-1))*0
# check by integrating over a period with concrete periodic test functions
import random
L=1
subs={W:sp.sin(2*sp.pi*x)*sp.cos(t)+sp.cos(4*sp.pi*x)*t, R:sp.cos(2*sp.pi*x)*t**2, Z:sp.sin(6*sp.pi*x)+t*sp.cos(2*sp.pi*x),
      S:sp.sin(2*sp.pi*x)*(1+t), mb:2+sp.sin(2*sp.pi*x)*sp.cos(t), b:sp.cos(2*sp.pi*x)+t, a:1+sp.sin(2*sp.pi*x)**2,
      F:sp.cos(2*sp.pi*x)*t, G:sp.sin(4*sp.pi*x), k1:t**2, k2:sp.sin(t)}
e2=expr.subs(subs).doit()
val=sp.integrate(sp.expand(e2.subs(t,sp.Rational(3,7))),(x,0,1))
print("Green identity: integral over the torus of d/dt(w sigma - z rho)+F sigma+zG with mean-zero z,sigma at t=3/7:",sp.simplify(val))
