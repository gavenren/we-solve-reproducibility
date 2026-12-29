"""Exact value for the square lattice (a=b=1/sqrt2) via the (2,4,infinity) triangle group.
The right isosceles triangle E with vertices 0 (lattice point), s/2, c=(1+i)s/2 (s = 1/sqrt2) is a fundamental domain of the
symmetry group of C minus Lambda; its hyperbolic metric is that of the hyperbolic triangle with angles 0, pi/2, pi/4.
Upper-half-plane prevertices 0,1,infinity for 0, s/2, c.
SC map: z(w) = C int_0^w t^{-3/4}(1-t)^{-1/2} dt, C = s/(2 B(1/4,1/2)); near infinity |z-c| ~ 4C |w|^{-1/4}.
Schwarz map (exponent differences 0, 1/2, 1/4): s0(w) = w^{-1/4} 2F1(3/8,3/8;5/4;1/w)/2F1(1/8,1/8;3/4;1/w) ~ w^{-1/4}.
Scale kappa so that the image of (0,1) is a geodesic (circle orthogonal to |z|=1); vertex c -> 0 in the disc.
Then lambda(c) = 2 kappa/(4C) and f'(0) = 2/lambda(c) = 4C/kappa."""
import mpmath as mp
mp.mp.dps=45
s=1/mp.sqrt(2); C=s/(2*mp.beta(mp.mpf(1)/4,mp.mpf(1)/2))
def s0(w): return w**(-mp.mpf(1)/4)*mp.hyp2f1(mp.mpf(3)/8,mp.mpf(3)/8,mp.mpf(5)/4,1/w)/mp.hyp2f1(mp.mpf(1)/8,mp.mpf(1)/8,mp.mpf(3)/4,1/w)
pts=[s0(mp.mpc(x,mp.mpf(10)**-40)) for x in (mp.mpf('0.2'),mp.mpf('0.5'),mp.mpf('0.8'))]
# circle through three points
z1,z2,z3=pts
w=(z3-z1)/(z2-z1); m=(z2-z1)*(w-abs(w)**2)/(2j*mp.im(w))+z1
rho=abs(z1-m)
print("check 4th point on circle:",mp.nstr(abs(s0(mp.mpc('0.35',mp.mpf(10)**-40))-m)-rho,5))
kappa=1/mp.sqrt(abs(m)**2-rho**2)
print("kappa =",kappa)
print("check side images: s0(3) arg =",mp.nstr(mp.arg(s0(mp.mpf(3))),5)," s0(-3) arg/pi =",mp.nstr(mp.arg(s0(mp.mpc(-3,1e-25)))/mp.pi,5))
print("square lattice: f'(0) = 4C/kappa =",mp.nstr(4*C/kappa,20))
G=1/mp.agm(1,mp.sqrt(2))
print("Gauss constant 1/agm(1,sqrt2) =",mp.nstr(G,40))
print("Gamma(1/4)^2/sqrt(8 pi^3)    =",mp.nstr(mp.gamma(mp.mpf(1)/4)**2/mp.sqrt(8*mp.pi**3),40))
print("f'(0) - G =",mp.nstr(4*C/kappa-G,5),"; kappa - 2^(5/2) pi^2/Gamma(1/4)^4 =",mp.nstr(kappa-2**mp.mpf(2.5)*mp.pi**2/mp.gamma(mp.mpf(1)/4)**4,5))
