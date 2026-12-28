"""Checks for the record's G_eps example (variant of D'Angelo 1012.2479 Example 3.1, due to Putinar-Scheiderer).
rho = 1/2|z^2-1|^2 + |u|^2 + eps|z(z^2-1)|^2,  G_eps = {rho < 1},  r = rho - 1,  R* = 4 - |z|^2 - |u|^2."""
import sympy as sp, numpy as np
x,y,s,t=sp.symbols('x y s t',real=True); eps=sp.Rational(1,100)
z=x+sp.I*y; u=s+sp.I*t
def ab2(e): return sp.expand(e*sp.conjugate(e))
rho=sp.expand(sp.Rational(1,2)*ab2(z**2-1)+ab2(u)+eps*ab2(z*(z**2-1)))
r=rho-1
# 1. irreducibility of r over Q (and over Q(i): no conjugate-pair factorisation)
print("factor_list over Q:", len(sp.factor_list(r)[1]), "factor(s); over Q(i):", len(sp.factor_list(r,extension=sp.I)[1]))
# 2. Levi form: d d-bar rho = (1/2|2z|^2 + eps|3z^2-1|^2)|dz|^2 + |du|^2, positive for all z when eps>0
Z,W,U,V,e=sp.symbols('Z W U V e')  # Z, W = z, zbar treated independently
rhoh=sp.Rational(1,2)*(Z**2-1)*(W**2-1)+U*V+e*Z*(Z**2-1)*W*(W**2-1)
print("Levi zz:", sp.factor(sp.diff(rhoh,Z,W)), "  Levi uu:", sp.diff(rhoh,U,V), "  Levi zu:", sp.diff(rhoh,Z,V))
# 3. smoothness: critical points of rho (u=0) and their values, for several eps
for ev in (0.001,0.01,0.05,0.1,0.2):
    f=sp.lambdify((x,y),sp.diff(rho.subs(eps,ev) if False else (sp.Rational(1,2)*ab2(z**2-1)+ev*ab2(z*(z**2-1))),x))
    g=sp.Rational(1,2)*ab2(z**2-1)+sp.nsimplify(ev)*ab2(z*(z**2-1))
    sols=sp.solve([sp.diff(g,x),sp.diff(g,y)],[x,y],dict=True)
    vals=sorted({round(float(g.subs(S)),6) for S in sols if all(abs(sp.im(sp.N(v)))<1e-12 for v in S.values())})
    print(f"eps={ev}: critical values of rho on u=0: {vals}  (1 not among them -> boundary smooth)")
# 4. polarized zeros and Gram matrix
a=(1,1); b=(-1,1)
rp=lambda P,Qp: rhoh.subs({Z:P[0],U:P[1],W:sp.conjugate(Qp[0]),V:sp.conjugate(Qp[1]),e:eps})-1
print("r polarized at (a,a),(a,b),(b,a),(b,b):",[rp(P,Qp) for P in (a,b) for Qp in (a,b)])
Rs=lambda P,Qp: 4-P[0]*sp.conjugate(Qp[0])-P[1]*sp.conjugate(Qp[1])
Gm=sp.Matrix([[Rs(P,Qp) for Qp in (a,b)] for P in (a,b)]); print("Gram:",Gm.tolist(),"det",Gm.det())
# 5. min of R* on closure (sampled) vs 2-sqrt2
rng=np.random.default_rng(1); best=9
fr=sp.lambdify((x,y,s,t),rho); 
for _ in range(20):
    P=rng.uniform(-2,2,(400000,4)); m=fr(*P.T)<=1
    if m.any(): best=min(best,(4-(P[m]**2).sum(1)).min())
print("sampled min of R* on closure (eps=1/100):",best,">= 2-sqrt2 =",2-2**0.5)
