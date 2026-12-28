# k203a, k204, k303a, k304 (pedal areas from a fixed point M, even N). Checks:
#  (1) Steiner: S(pedal_M) = S(pedal_O) + (|M|^2/8) sum sin(2 phi_i), phi_i = pi - theta_i (exterior angles), for P and P' (even N: centre O);
#  (2) the tangent-length formulas sum sin(2 phi_i) = F1(t), sum sin(phi_i + phi_{i+1}) = F2(t) (outer polygon, theta'_i = (theta_i+theta_{i+1})/2);
#  (3) F1/S, F2/S and the focal pedal areas over S are constant for even N;
#  (4) S(pedal_M)/S constant for several M, and the four record quantities.
exec(open("k605_k606_check.py").read().split("\nfor (a, b) in [(1.5")[0])
def angs(P):
    N = len(P); th = []
    for i in range(N):
        u = P[i-1]-P[i]; v = P[(i+1) % N]-P[i]; th.append(np.arccos(u@v/np.linalg.norm(u)/np.linalg.norm(v)))
    return np.array(th)
O = np.zeros(2); Ms = [np.array([0.37, -0.81]), np.array([2.0, 1.3]), np.array([-0.2, 0.05])]
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.])
  for N in (4, 6, 8, 10, 12, 14):
    acm, bcm = C.caustic(mpf(a), mpf(b), N, 1); rows = []; st = 0; fe = 0
    for kk in range(5):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), acm, bcm, mpf(kk)*mpf('0.617')+mpf('0.05'), N); P = [np.array([float(u[0]),float(u[1])]) for u in Ps]
        Pp = tangents_outer(P, a, b); t, pol, I, r = tl(P, f1); S = area(pol)
        ph = np.pi-angs(P); php = np.pi-angs(Pp)
        for M in Ms:
            for Q, f in ((P, ph), (Pp, php)):
                st = max(st, abs(area(pedal(Q, M)) - area(pedal(Q, O)) - M@M/8*np.sum(np.sin(2*f))))
        # tangent-length formulas, with sin/cos phi from the triangle L A_i A_{i+1} (sides mu t_i, mu t_{i+1}, t_i+t_{i+1})
        mu = np.sqrt(np.linalg.norm(pol[0]-f1)/t[0]) if False else None
        th_t = []
        LA = [np.linalg.norm(V-f1) for V in pol]; muv = LA[0]/t[0]
        for i in range(N):
            x, y = t[i], t[(i+1) % N]
            cph = (muv**2*(x*x+y*y)-(x+y)**2)/(2*muv**2*x*y); th_t.append(np.arccos(np.clip(cph, -1, 1)))
        th_t = np.array(th_t)
        F1 = np.sum(np.sin(2*th_t)); F2 = np.sum(np.sin(th_t + np.roll(th_t, -1)))
        fe = max(fe, abs(F1 - np.sum(np.sin(2*ph))), abs(F2 - np.sum(np.sin(2*php))))
        A = area(P); Ap = area(Pp)
        rows.append([F1/S, F2/S, area(pedal(P, f1))/S, area(pedal(Pp, f1))/S] + [area(pedal(P, M))/S for M in Ms] + [area(pedal(Pp, M))/S for M in Ms]
                    + [A*area(pedal(P, Ms[0])), A/area(pedal(P, Ms[0])), Ap*area(pedal(Pp, Ms[0])), Ap/area(pedal(Pp, Ms[0]))])
    o = np.array(rows); rel = lambda j: np.ptp(o[:,j])/max(abs(o[:,j].mean()), 1e-300)
    print(a, N, "steiner %.1e | t-formulas %.1e | F1/S %.0e F2/S %.0e foc %.0e %.0e | A_M/S %s | k203a AA_M %.0e k204 A/A_M %.0e k303a A'A'_M %.0e k304 A'/A'_M %.0e" % (
        st, fe, rel(0), rel(1), rel(2), rel(3), ' '.join('%.0e' % rel(j) for j in range(4, 10)), rel(10), rel(11), rel(12), rel(13)))
