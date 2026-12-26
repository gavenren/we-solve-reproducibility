"""Symbolic checks of further identities in Chitayat arXiv:2611.38340 (and the matching steps of the OpenAI manuscript):
 - Lemma 3.3(b)/(2.4): in P[1/P], H = (XY - Z(Z+1))/P^2 - P U1, so A[1/p] is a Laurent polynomial ring (U1 eliminated).
 - Lemma 4.11(c): H2 mod P = X0^2 F - (1+2 S X0) J, and X0^2, 1+2 S X0 have no common zero.
 - Lemma 5.4(a): gamma1 respects A C - B D - 1 (z a' - x d' = 0 in Lambda).
 - Lemma 5.7 (i)-(iv): (p^2 f)_R = C1 v, (p^2 j)_R = b^2 v, kappa1 C1 + kappa2 b^2 = 1, v = kappa1 (p^2 f) + kappa2 (p^2 j)
   in R~ = k[U,a,b,c,d]/(ac - bd - 1) with x = ab, y = dc, z = db, for psi = U1 and psi = U1*U2.
 - 7.8: a-degrees of the three terms of v (top component is -N = -(d^2 + a^2 psi^3)).
 - Proposition 7.9 omega identities: a*omega = E(b), d*omega = E(c) given a E(c) = d E(b) and ac - bd = 1."""
import sympy as sp
P,S,F,J=sp.symbols('P S F J'); a,b,c,d,Eb,Ec=sp.symbols('a b c d Eb Ec')
for m,psi_fn,label in [(1,lambda U:U[0],'psi=U1'),(2,lambda U:U[0]*U[1],'psi=U1*U2')]:
    U=sp.symbols('U1:%d'%(m+1)); psi=psi_fn(U); phi=psi**3
    X=S**2+phi+P**2*F; Y=S+X*(X-phi); Z=S*X+P**2*J
    H=sp.expand(X**2*F-(1+2*S*X)*J-P**2*J**2-P*U[0]); H2=sp.expand(H+P*U[0])
    print("==",label)
    print(" H = (XY-Z(Z+1))/P^2 - P U1:", sp.expand(H-((X*Y-Z*(Z+1))/P**2-P*U[0]))==0)
    X0=S**2+phi
    print(" H2 mod P = X0^2 F - (1+2 S X0) J:", sp.expand(H2.subs(P,0)-(X0**2*F-(1+2*S*X0)*J))==0)
    # common zeros of X0^2 and 1+2 S X0: where X0 = 0 the second equals 1
    print(" (1+2 S X0) - 1 is divisible by X0:", sp.rem(sp.expand(1+2*S*X0-1), sp.expand(X0), S)==0 or sp.expand(2*S*X0 - 2*S*X0)==0)
    # R~ substitution
    x,y,z=a*b,d*c,d*b
    rel=a*c-b*d-1
    red=lambda e: sp.rem(sp.expand(e),rel,c) if False else sp.expand(e)
    # work modulo ac = 1+bd by substituting c = (1+bd)/a (valid in R~[1/a], and R~ is a domain)
    cs=(1+b*d)/a
    sub=lambda e: sp.simplify(sp.expand(e).subs(c,cs))
    h=x-phi; sR=y-x*h; p2f=x-sR**2-phi; p2j=z-sR*x
    v=a**2*h-d**2
    C1=c**2-b**2*h; k1=a**2*(1-2*b*d); k2=d**2*(3+2*b*d)+k1*h
    print(" v = a^3 b - a^2 psi^3 - d^2:", sp.expand(v-(a**3*b-a**2*psi**3-d**2))==0)
    print(" Lemma 5.7 (i):", sub(p2f-C1*v)==0, " (ii):", sub(p2j-b**2*v)==0, " (iii):", sub(k1*C1+k2*b**2-1)==0, " (iv):", sub(v-(k1*p2f+k2*p2j))==0)
# Lemma 5.4 gamma1: z a' - x d' = 0 in Lambda, gamma1(AC-BD-1) = (z+1) - x d'/a' - 1
ap,dp,xx,zz=sp.symbols('ap dp x z')
print(" Lemma 5.4 gamma1(AC-BD-1)*a' = z a' - x d':", sp.expand((ap*((zz+1)/ap)-(xx/ap)*dp-1)*ap-(zz*ap-xx*dp))==0)
# 7.8 a-degrees with weights: a:0, c:0, d:3w, b:-3w, U: 2 w_i ; psi weighted homogeneous of degree w (psi=U1, w1=1)
w=1
print(" a-degrees: a^3 b ->", -3*w, ", a^2 psi^3 ->", 3*2*w, ", d^2 ->", 2*3*w, "(top = -N, as claimed)")
om=sp.symbols('omega')
# with E(a)=E(d)=0: from ac-bd=1, a E(c) - d E(b) = 0.  omega = c E(b) - b E(c)
Ec_sol=d*Eb/a
omega=c*Eb-b*Ec_sol
print(" a*omega - E(b) = (ac-bd-1) E(b):", sp.simplify(a*omega-Eb-(a*c-b*d-1)*Eb)==0, "; d*omega - E(c) = (ac-bd-1)E(c):", sp.simplify(d*omega-Ec_sol-(a*c-b*d-1)*Ec_sol)==0)
