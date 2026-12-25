"""Check of the Guo-Hu counterexample (arXiv:2609.04279) to Hayman Problem 6.10.

F(z)=z+alpha/z, G'(z)=(1-beta z^-3)^(2/3), H=(3/5)F+(2/5)G.
Checks |alpha|,|beta|<1 (so F, G are exterior convex by the criterion
Re(1+zf''/f')>0), the injectivity tail sum S<1 for H, and evaluates
Re(1+zH''/H') at z0=400/399 in high precision; also scans |z|=rho to show
the region where the criterion fails, and checks that the boundary curve
H(rho e^{it}) has turning (curvature sign change) for rho near 1.
"""
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 30
q = mp.mpc(mp.mpf(1)/3, -mp.mpf(1)/6); w = 1 - q**3; r = mp.mpf(399)/400
alpha = mp.mpc(mp.mpf(8)/9, mp.mpf(4)/9); beta = w / r**3
print("|alpha|^2 =", mp.nstr(abs(alpha)**2, 10), " |beta| =", mp.nstr(abs(beta), 12))
# exact: r^6 - |w|^2 > 0
w2 = Fr(107,108)**2 + Fr(11,216)**2
print("exact r^6-|w|^2 =", Fr(399,400)**6 - w2, ">0:", Fr(399,400)**6 - w2 > 0)
S = mp.mpf(3)/5*abs(alpha) + mp.mpf(2)/5*(1 - (1-abs(beta))**(mp.mpf(2)/3))
print("tail sum S =", mp.nstr(S, 12), "(<1 gives univalence of H)")
Fp  = lambda z: 1 - alpha/z**2
Fpp = lambda z: 2*alpha/z**3
Gp  = lambda z: mp.exp(mp.mpf(2)/3*mp.log(1 - beta/z**3))   # principal branch
Gpp = lambda z: Gp(z) * (mp.mpf(2)/3) * (3*beta/z**4) / (1 - beta/z**3)
Hp  = lambda z: mp.mpf(3)/5*Fp(z) + mp.mpf(2)/5*Gp(z)
Hpp = lambda z: mp.mpf(3)/5*Fpp(z) + mp.mpf(2)/5*Gpp(z)
crit = lambda z: mp.re(1 + z*Hpp(z)/Hp(z))
z0 = mp.mpf(400)/399
print("Re(1+z0 H''(z0)/H'(z0)) =", mp.nstr(crit(z0), 20))
# sanity: F and G criteria positive at z0
print("F crit:", mp.nstr(mp.re(1+z0*Fpp(z0)/Fp(z0)),8), " G crit:", mp.nstr(mp.re(1+z0*Gpp(z0)/Gp(z0)),8))
for rho in [1.0001, 1.001, 1.0025, 1.005, 1.01, 1.02]:
    vals = [crit(rho*mp.expj(2*mp.pi*k/4000)) for k in range(4000)]
    neg = sum(v < 0 for v in vals)
    print(f"rho={rho}: min crit {mp.nstr(min(vals),6)}, {neg}/4000 sample points negative")
# exact value over Q(i), using G'(z0) = q^2 (principal branch, arg q in (-pi/6,0))
import sympy as sp
I = sp.I; qs = sp.Rational(1,3) - I/6; rs = sp.Rational(399,400); al = sp.Rational(8,9) + 4*I/9
ws = 1 - qs**3
D = sp.Rational(3,5)*(1 - al*rs**2) + sp.Rational(2,5)*qs**2
A = sp.Rational(3,5)*al*rs**2 + sp.Rational(2,5)*ws/qs
val = sp.nsimplify(sp.simplify(sp.expand((D + 2*A)/D)))
print("exact (D+2A)/D =", sp.simplify(val), " real part =", sp.re(val))
