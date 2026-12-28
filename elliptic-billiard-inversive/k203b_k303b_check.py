# k203b / k303b, odd N (winding number one): A A_O and A' A'_O constant. Checks
#  (1) G1(u) G1(u + delta/4) is constant (quarter-shift lemma);
#  (2) L(w) = sum D1(w_i) dn(w_i) dn(w_{i+1}) equals c_L G1(w)  (gives A_O = const * G1(u0 + delta/4));
#  (3) L'(u) = sum D1(u_i) / (g(u_i) g(u_{i+1})), g = 1 - (c^2/a^2) sn^2, equals c' G1(u + delta/4) (gives A'_O);
#  (4) A_O = (b_c^3/(2 a_c)) sum D1(v_i)/(dn^2 v_i dn^2 v_{i+1}), v_i = u_i + delta/2, and A'_O = (b^3/(2a)) L'(u0), against true areas;
#  (5) A A_O and A' A'_O constant; (6) the points alpha = iK' + K - delta/2: g(alpha) = g(alpha + delta) = 0, D1(alpha) = 0 (mpmath, complex).
exec(open("k107_k108_check.py").read().split("\nfor (a, b) in [(1.5")[0])
from scipy.special import ellipkinc, ellipj, ellipk
import mpmath as mp
def J(u, m):
    s, c, d, _ = ellipj(u, m); return s, c, d
def D1(u, d, m):
    s0, c0_, _ = J(u, m); s1, c1, _ = J(u+d, m); return s0*c1 - c0_*s1
O = np.zeros(2)
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b)
  for N in (3, 5, 7, 9, 11):
    acm, bcm = C.caustic(mpf(a), mpf(b), N, 1); ac, bc = float(acm), float(bcm); m = c0**2/ac**2; K = ellipk(m); beta = c0**2/a**2
    rows = []; ferr = 0
    for kk in range(6):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), acm, bcm, mpf(kk)*mpf('0.517')+mpf('0.05'), N); P = [np.array([float(u[0]),float(u[1])]) for u in Ps]
        phi = np.unwrap([np.arctan2(p[0]/a, p[1]/b) for p in P]); uu = ellipkinc(phi, m); d = uu[1]-uu[0]; u0 = uu[0]
        G1 = lambda u: sum(D1(u+i*d, d, m) for i in range(N))
        L = lambda w: sum(D1(w+i*d, d, m)*J(w+i*d, m)[2]*J(w+(i+1)*d, m)[2] for i in range(N))
        g = lambda u: 1-beta*J(u, m)[0]**2
        Lp = lambda u: sum(D1(u+i*d, d, m)/(g(u+i*d)*g(u+(i+1)*d)) for i in range(N))
        Pp = tangents_outer(P, a, b); A, Ap, AO, ApO = area(P), area(Pp), area(pedal(P, O)), area(pedal(Pp, O))
        AOf = bc**3/(2*ac)*sum(D1(u0+d/2+i*d, d, m)/(J(u0+d/2+i*d, m)[2]**2*J(u0+d/2+(i+1)*d, m)[2]**2) for i in range(N))
        ApOf = b**3/(2*a)*Lp(u0)
        ferr = max(ferr, abs(AOf-AO)/abs(AO), abs(ApOf-ApO)/abs(ApO), abs(a*b/2*G1(u0)-A)/abs(A))
        rows.append((G1(u0)*G1(u0+d/4), L(u0+0.3)/G1(u0+0.3), Lp(u0)/G1(u0+d/4), A*AO, Ap*ApO))
    o = np.array(rows); rel = lambda j: np.ptp(o[:,j])/abs(o[:,j].mean())
    mp.mp.dps = 30; Kp = mp.ellipk(1-m); al = 1j*Kp + K - d/2
    snf = lambda z: mp.ellipfun('sn', z, m=m); cnf = lambda z: mp.ellipfun('cn', z, m=m)
    gz = lambda z: 1-beta*snf(z)**2; D1z = lambda z: snf(z)*cnf(z+d)-cnf(z)*snf(z+d)
    print(a, N, "area formulas rel err %.1e | G1(u)G1(u+d/4) %.0e | L/G1 %.0e | L'/G1(u+d/4) %.0e | k203b A A_O %.0e | k303b A'A'_O %.0e | |g(al)| %.0e |g(al+d)| %.0e |D1(al)| %.0e" % (
        ferr, rel(0), rel(1), rel(2), rel(3), rel(4), abs(gz(al)), abs(gz(al+d)), abs(D1z(al))))
