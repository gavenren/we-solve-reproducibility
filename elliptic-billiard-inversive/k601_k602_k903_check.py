# k602: prod_i q_{1,i} q_{2,i} / B^N = 1 (B = squared minor semi-axis of the caustic); k601: (sum q_1)(sum q_2) and
# k903a: A_1^dagger A_2^dagger constant for odd N (they vary for even N, as the records restrict); conj err: the
# polar polygon of the centrally reflected orbit has tangent lengths q/t_i (Tran 2611.20477, Prop. 3.4 and Sec. 6.1).
exec(open('screen.py').read().split("a, b = 1.5")[0])
def dist_line(F, U, V):
    d = V - U; n = np.array([-d[1], d[0]])/np.linalg.norm(d); return abs((F-U)@n)
def tl(P, f):
    pol = antiped([inv(X, f) for X in P], f); I, r, err = incircle_center(pol)
    n = len(pol); B = [foot(I, pol[i], pol[(i+1)%n]) for i in range(n)]
    return np.array([np.linalg.norm(pol[i]-B[i]) for i in range(n)]), pol, I, r
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.]); f2 = -f1
  for N in (3,4,5,6,7,8,9):
    ac, bc = C.caustic(mpf(a), mpf(b), N, 1); Bc = float(bc)**2; rows = []
    for kk in range(4):
        Ps, _, _ = C.orbit(mpf(a), mpf(b), ac, bc, mpf(kk)*mpf('0.917')+mpf('0.05'), N)
        P = [np.array([float(p[0]), float(p[1])]) for p in Ps]; n = N
        q1 = [dist_line(f1, P[i], P[(i+1)%n]) for i in range(n)]; q2 = [dist_line(f2, P[i], P[(i+1)%n]) for i in range(n)]
        k602 = np.prod(q1)*np.prod(q2)/Bc**N
        k601 = sum(q1)*sum(q2)
        A1 = area([inv(X, f1) for X in P]); A2 = area([inv(X, f2) for X in P]); k903 = A1*A2
        t, pol, I, r = tl(P, f1); tS, _, _, _ = tl([-X for X in P], f1)
        O, R = circfit(pol); d = np.linalg.norm(O-I); qq = np.sqrt(((R-d)**2-r*r)*((R+d)**2-r*r))
        conj = np.max(np.abs(np.sort(tS) - np.sort(qq/t)))
        rows.append((k602, k601, k903, conj))
    o = np.array(rows)
    print(a, N, "k602/B^2N %.12f ±%.1e | k601 %.10f ±%.1e | k903a %.10f ±%.1e | conj err %.1e" % (o[:,0].mean(), np.ptp(o[:,0]), o[:,1].mean(), np.ptp(o[:,1]), o[:,2].mean(), np.ptp(o[:,2]), o[:,3].max()))
