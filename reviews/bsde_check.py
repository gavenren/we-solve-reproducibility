"""Checks for the BSDE nonuniqueness counterexample (We-Solve con for prb_ed8d8c6f..., author jbaelaw).
Symbolic Ito drifts (sympy) and numerical checks of the secant construction and of u."""
import sympy as sp, mpmath as mp, random
r,t,A,h,q=sp.symbols('r t A h q',positive=True)
# Ito for dR = dB + dt/R: drift of f(R,A) with dA = R^-2 dt is f_r/R + f_rr/2 + f_A/R^2; diffusion f_r
def ito(f): return sp.simplify(sp.diff(f,r)/r+sp.diff(f,r,2)/2+sp.diff(f,A)/r**2), sp.simplify(sp.diff(f,r))
assert ito(1/r)==(0,-1/r**2)
assert ito(r**2)==(3,2*r)
L=r**sp.Rational(-1,2)*sp.exp(A/8); dr,df=ito(L)
assert sp.simplify(dr)==0 and sp.simplify(df+L/(2*r))==0
print("Ito: d(1/R)=-R^-2 dB, d(R^2)=2R dB+3dt, dL=-(L/2R) dB  OK")
# secant identity and root a(r,q)
s0=2*mp.sin(0.5)
def s(qq): return mp.mpf(1) if qq==0 else mp.sin(qq/2)/(qq/2)
def F(a,qq): return mp.sin(a)*mp.cos(qq/2)+a*mp.cos(a)*s(qq)
g=lambda z: abs(z)*mp.sin(abs(z))
random.seed(1); worst=0
for _ in range(2000):
    rr=mp.mpf(10)**random.uniform(-3,3); qq=-mp.mpf(random.random())
    k=mp.ceil(1/(2*mp.pi*s0*rr)); lo=2*mp.pi*k+mp.pi/2; hi=(2*k+1)*mp.pi
    assert F(lo,qq)>0 and F(hi,qq)<=-1/rr
    # strict decrease on a grid
    xs=[lo+(hi-lo)*i/50 for i in range(51)]; vals=[F(x,qq) for x in xs]
    assert all(vals[i+1]<vals[i] for i in range(50))
    a=mp.findroot(lambda x:F(x,qq)+1/rr,(lo,hi),solver='bisect')
    assert a<=1/(s0*rr)+3*mp.pi and a-qq/2>0
    worst=max(worst,abs(g(a+qq/2)-g(a-qq/2)+qq/rr))
print("secant: root exists, monotone, bound a<=1/(s0 r)+3pi, |g(a+q/2)-g(a-q/2)+q/r| max",mp.nstr(worst,3))
# u(h,r): heat equation and bounds, T=1
T=1
u=lambda hh,rr: mp.quad(lambda ss: mp.ncdf(-rr/mp.sqrt(ss)),[0,hh])/(2*mp.sqrt(T))
mp.mp.dps=30; worst=0
for hh,rr in [(0.3,0.5),(0.7,1.2),(1.0,0.05),(0.05,2.0),(0.9,3.0)]:
    e=mp.mpf('1e-5')
    uh=(u(hh+e,rr)-u(hh-e,rr))/(2*e); ur=(u(hh,rr+e)-u(hh,rr-e))/(2*e)
    urr=(u(hh,rr+e)-2*u(hh,rr)+u(hh,rr-e))/e**2
    worst=max(worst,abs(uh-urr/2)); assert -1<=ur<=0 and 0<u(hh,rr)<=mp.sqrt(T)/4
print("u: |u_h - u_rr/2| max",mp.nstr(worst,3),"; -1<=u_r<=0 and 0<u<=sqrt(T)/4 at test points")
print("all checks passed")
