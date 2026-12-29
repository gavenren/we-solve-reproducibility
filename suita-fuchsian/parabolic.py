"""Equality case: cyclic parabolic Gamma (quotient = punctured disc, where Suita's equality holds).
In H, gamma^n(z)=z+n; Cayley map w=(z-i)/(z+i) sends i to 0. Then gamma^n(0)=n/(n+2i) and (gamma^n)'(0)=-4/(n+2i)^2.
Closed forms: S = sum_n -4/(n+2i)^2 = 4 pi^2/sinh(2pi)^2 and P = prod_{n!=0} n^2/(n^2+4) = (2pi/sinh 2pi)^2: S = P exactly."""
import mpmath as mp
mp.mp.dps=40
S=mp.nsum(lambda n: -4/(n+2j)**2,[-mp.inf,mp.inf])
P=mp.nprod(lambda n: n**2/(n**2+4),[1,mp.inf])**2
print("S (numeric) =",mp.nstr(S,30)); print("P (numeric) =",mp.nstr(P,30)); print("4pi^2/sinh(2pi)^2 =",mp.nstr(4*mp.pi**2/mp.sinh(2*mp.pi)**2,30))
