# k807-k810: midpoint polygons. Checks
#  (1) Jacobi parametrization: P_i = (a sn u_i, b cn u_i), u_i = u_0 + i*delta, m = k^2 = c^2/a_c^2, and the contact points
#      P''_i = (a_c sn(u_i + delta/2), b_c cn(u_i + delta/2)); cn(delta/2) = b_c/b, dn(delta/2) = a b_c/(a_c b);
#  (2) S(mid P)/A = S(mid P'')/A'' = 1/2 + rho/4 with rho = [(1-dn 2d)/sn 2d] / [(1-dn d)/sn d];
#  (3) A''/A = a_c b_c/(a b) for odd N;
#  (4) the record quantities A A_mid(P''), A/A_mid(P''), A' A_mid(P), A'/A_mid(P).
exec(open("k107_k108_check.py").read().split("\nfor (a, b) in [(1.5")[0])
from scipy.special import ellipkinc, ellipj
mid = lambda W: [(W[i]+W[(i+1) % len(W)])/2 for i in range(len(W))]
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b)
  for N in (5, 6, 7, 8, 9, 10, 12):
    acm, bcm = C.caustic(mpf(a), mpf(b), N, 1); ac, bc = float(acm), float(bcm); m = c0**2/ac**2
    rows = []; perr = 0; herr = 0
    for kk in range(5):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), acm, bcm, mpf(kk)*mpf('0.617')+mpf('0.05'), N); P = [np.array([float(u[0]),float(u[1])]) for u in Ps]
        phi = np.unwrap([np.arctan2(p[0]/a, p[1]/b) for p in P]); u = ellipkinc(phi, m); d = u[1]-u[0]
        Pc = contact(P, ac, bc); Pp = tangents_outer(P, a, b)
        for i in range(N):
            sn, cn, dn, _ = ellipj(u[0]+i*d, m); perr = max(perr, np.linalg.norm(P[i]-np.array([a*sn, b*cn])))
            sn, cn, dn, _ = ellipj(u[0]+i*d+d/2, m); perr = max(perr, np.linalg.norm(Pc[i]-np.array([ac*sn, bc*cn])))
        _, cnh, dnh, _ = ellipj(d/2, m); herr = max(herr, abs(abs(cnh)-bc/b), abs(dnh-a*bc/(ac*b)))
        s1, _, d1, _ = ellipj(d, m); s2, _, d2, _ = ellipj(2*d, m); rho = ((1-d2)/s2)/((1-d1)/s1)
        A, A1, A2 = area(P), area(Pp), area(Pc); M1, M2 = area(mid(P)), area(mid(Pc))
        rows.append((M1/A-(0.5+rho/4), M2/A2-(0.5+rho/4), A2/A, A*M2, A/M2, A1*M1, A1/M1))
    o = np.array(rows); rel = lambda j: np.ptp(o[:,j])/abs(o[:,j].mean())
    print(a, N, "param %.1e half-step %.1e | mid(P)/A - formula %.1e, mid(P'')/A'' - formula %.1e | A''/A %.12f (a_cb_c/ab %.12f) | k807 AM'' %.0e k808 A/M'' %.0e k809 A'M %.0e k810 A'/M %.0e" % (
        perr, herr, np.abs(o[:,0]).max(), np.abs(o[:,1]).max(), o[:,2].mean(), ac*bc/(a*b), rel(3), rel(4), rel(5), rel(6)))
