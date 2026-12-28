# Corrected k107/k108 (see We-Solve/research#1480, #1481): for N = 0 mod 4, A'/(A H) is constant; for N = 2 mod 4,
# A' H / A is constant, where H = prod sin(theta_i/2). Checks the ingredients:
#  (1) P'_i = diag(a^2/ac^2, b^2/bc^2) P''_i (pole w.r.t. E vs contact point with the caustic of the same line);
#  (2) H = kappa * prod(t_i+t_{i+1}) / prod t_i (tangent lengths of the polar polygon at f1);
#  (3) prod(t_i+t_{i+1}) / (sum t_i)^2 is constant for even N;
#  (4) the two corrected quantities.
exec(open("k605_k606_check.py").read().split("\nfor (a, b) in [(1.5")[0])
def contact(P, ac, bc):
    out = []
    for i in range(len(P)):
        U, V = P[i], P[(i+1) % len(P)]; dv = V-U; n = np.array([-dv[1], dv[0]]); n /= np.linalg.norm(n); cst = n@U
        out.append(np.array([ac*ac*n[0], bc*bc*n[1]])/cst)
    return out
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.])
  for N in (4, 5, 6, 8, 10, 12, 14, 16):
    acm, bcm = C.caustic(mpf(a), mpf(b), N, 1); ac, bc = float(acm), float(bcm); rows = []
    for kk in range(5):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), acm, bcm, mpf(kk)*mpf('0.617')+mpf('0.05'), N); P = [np.array([float(u[0]),float(u[1])]) for u in Ps]
        Pp = tangents_outer(P, a, b); Pc = contact(P, ac, bc)
        e1 = max(np.linalg.norm(Pp[i] - np.array([a*a/(ac*ac)*Pc[i][0], b*b/(bc*bc)*Pc[i][1]])) for i in range(N))
        t, pol, I, r = tl(P, f1); A = area(P); Ap = area(Pp)
        H = 1.
        for i in range(N):
            u = P[i-1]-P[i]; v = P[(i+1) % N]-P[i]; H *= np.sin(np.arccos(u@v/np.linalg.norm(u)/np.linalg.norm(v))/2)
        Pi_s = np.prod([t[i]+t[(i+1) % N] for i in range(N)])
        rows.append((e1, H*np.prod(t)/Pi_s, Pi_s/np.sum(t)**2, Ap/(A*H), Ap*H/A))
    o = np.array(rows); rel = lambda c: np.ptp(o[:,c])/abs(o[:,c].mean())
    print(a, N, "(1) %.1e | (2) H*prod t/prod(t+t') rel var %.1e | (3) prod(t+t')/(sum t)^2 rel var %.1e | (4) A'/(AH) %.1e, A'H/A %.1e" % (o[:,0].max(), rel(1), rel(2), rel(3), rel(4)))
