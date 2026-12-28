# k403a (odd N, M = O): A_O * A*_O constant. Checks
#  (1) A*_O / G1(u0) constant (antipedal area from the centre is a multiple of the billiard area), A_O / G1(u0 + delta/4) constant;
#  (2) at the zeros of D1: u = iK' + K - delta/2 gives X(u+delta) = X(u) (numerator of the antipedal vertex vanishes),
#      u = iK' - delta/2 gives X(u+delta) = -X(u) (genuine simple pole, in the class of iK');
#  (3) at u_i = iK' the double-pole coefficient is proportional to D2(iK' - delta) = 0;
#  (4) A_O A*_O constant.
exec(open("k107_k108_check.py").read().split("\nfor (a, b) in [(1.5")[0])
exec(open('antipedal_helper.py').read().split('for (a,b)')[0])
from scipy.special import ellipkinc, ellipj, ellipk
import mpmath as mp
def D1(u, d, m):
    s0, c0_, _, _ = ellipj(u, m); s1, c1, _, _ = ellipj(u+d, m); return s0*c1 - c0_*s1
O = np.zeros(2)
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b)
  for N in (3, 5, 7, 9, 11):
    acm, bcm = C.caustic(mpf(a), mpf(b), N, 1); ac, bc = float(acm), float(bcm); m = c0**2/ac**2; K = ellipk(m)
    rows = []
    for kk in range(6):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), acm, bcm, mpf(kk)*mpf('0.517')+mpf('0.05'), N); P = [np.array([float(u[0]),float(u[1])]) for u in Ps]
        phi = np.unwrap([np.arctan2(p[0]/a, p[1]/b) for p in P]); uu = ellipkinc(phi, m); d = uu[1]-uu[0]; u0 = uu[0]
        G1 = lambda u: sum(D1(u+i*d, d, m) for i in range(N))
        AO = area(pedal(P, O)); As = area(antiped(P, O))
        rows.append((As/G1(u0), AO/G1(u0+d/4), AO*As))
    o = np.array(rows); rel = lambda j: np.ptp(o[:,j])/abs(o[:,j].mean())
    mp.mp.dps = 30; Kp = mp.ellipk(1-m)
    X = lambda z: mp.matrix([a*mp.ellipfun('sn', z, m=m), b*mp.ellipfun('cn', z, m=m)])
    z1 = 1j*Kp + K - d/2; z2 = 1j*Kp - d/2
    e1 = mp.norm(X(z1+d)-X(z1)); e2 = mp.norm(X(z2+d)+X(z2))
    sn = lambda z: mp.ellipfun('sn', z, m=m); cn = lambda z: mp.ellipfun('cn', z, m=m)
    D2 = sn(1j*Kp-d)*cn(1j*Kp+d) - cn(1j*Kp-d)*sn(1j*Kp+d)
    print(a, N, "A*_O/G1 %.0e | A_O/G1(u+d/4) %.0e | k403a A_O A*_O %.0e | |X(z1+d)-X(z1)| %.0e |X(z2+d)+X(z2)| %.0e | |D2(iK'-d)| %.0e" % (rel(0), rel(1), rel(2), e1, e2, abs(D2)))
