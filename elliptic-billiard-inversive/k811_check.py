# k811 numerical check of the reduction used in the proof: Sum w^2 constant, and the tangent-length
# invariants W, W_2, W_3, F4 = sum t_i t_{i+1} t_{i+2} t_{i+3} of the (bicentric) polar polygon constant (tau = 1).
# Rows with tau > 1 are a FAILED incircle fit (tangerr large), not data: the proof covers winding number one only.
exec(open('screen.py').read().split("a, b = 1.5")[0])
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c = np.sqrt(a*a - b*b); f1 = np.array([-c, 0.])
  for N, tau in [(3,1),(4,1),(5,1),(6,1),(7,1),(8,1),(5,2),(7,2),(7,3)]:
    ac, bc = C.caustic(mpf(a), mpf(b), N, tau)
    out = []
    for k in range(4):
        s = mpf(k)*mpf('0.917') + mpf('0.05')
        Ps, _, _ = C.orbit(mpf(a), mpf(b), ac, bc, s, N)
        P = [np.array([float(p[0]), float(p[1])]) for p in Ps]
        Q = [inv(X, f1) for X in P]; pol = antiped(Q, f1)
        cen, r, err = incircle_center(pol)
        n = N; dual = [inv(X, cen) for X in pol]
        w2 = sum(np.sum((dual[i]-dual[(i+1)%n])**2) for i in range(n))
        # tangent lengths t_i from vertex pol[i]
        t = [np.sqrt(max(np.sum((pol[i]-cen)**2) - r*r, 0)) for i in range(n)]
        W = sum(t[i]*t[(i+1)%n] for i in range(n)); W2 = sum(t[i]*t[(i+2)%n] for i in range(n)); W3 = sum(t[i]*t[(i+3)%n] for i in range(n))
        F4 = sum(t[i]*t[(i+1)%n]*t[(i+2)%n]*t[(i+3)%n] for i in range(n))
        out.append((w2, W, W2, W3, F4, err))
    o = np.array(out)
    print(a, N, tau, "w2 %.10f ±%.1e | W ±%.1e W2 ±%.1e W3 ±%.1e F4 ±%.1e | tangerr %.1e" % (o[:,0].mean(), np.ptp(o[:,0]), np.ptp(o[:,1]), np.ptp(o[:,2]), np.ptp(o[:,3]), np.ptp(o[:,4]), o[:,5].max()))
