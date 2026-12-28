# k120: sum_i cos(angle P_i f1 P_{i+1}) = N - 2W/k, W = sum t_i t_{i+1}, k = R^2 - d^2 (tangent lengths of the polar polygon).
exec(open("k605_k606_check.py").read().split("\nfor (a, b) in [(1.5")[0])
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.])
  for N in (3, 4, 5, 6, 7, 8, 11):
    ac, bc = C.caustic(mpf(a), mpf(b), N, 1); rows = []
    for kk in range(5):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), ac, bc, mpf(kk)*mpf('0.617')+mpf('0.05'), N); P = [np.array([float(u[0]),float(u[1])]) for u in Ps]
        t, pol, I, r = tl(P, f1); O, R = circfit(pol); d = np.linalg.norm(O-I); k = R*R-d*d
        s = sum((P[i]-f1)@(P[(i+1)%N]-f1)/np.linalg.norm(P[i]-f1)/np.linalg.norm(P[(i+1)%N]-f1) for i in range(N))
        W = sum(t[i]*t[(i+1)%N] for i in range(N)); s2 = sum(t[i]**2/(t[i]**2+r*r) for i in range(N))
        rows.append((s, abs(s-(N-2*W/k)), abs(s2-W/k)))
    o = np.array(rows)
    print(a, N, "sum cos = %.12f, variation %.1e | |sum cos - (N - 2W/k)| %.1e | |sum t^2/(t^2+r^2) - W/k| %.1e" % (o[:,0].mean(), np.ptp(o[:,0]), o[:,1].max(), o[:,2].max()))
