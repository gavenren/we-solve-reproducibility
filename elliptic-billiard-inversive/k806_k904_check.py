# k806a (A'_j^dagger / A_j^dagger, all N) and k904a (A'_1^dagger A'_2^dagger, odd N): checks that
# A'_1^dagger = (1/2) sum_a r (t_a + t_{a+1}) g(t_a) g(t_{a+1}), g(t) = (r^2 - l^2 + (mu^2-1) t^2) / (2 (r^2 + t^2))  (up to sign),
# that A'_1^dagger / S and A_1^dagger / S are constant (all N), and A'_1^dagger A'_2^dagger (odd N).
exec(open("k605_k606_check.py").read().split("\nfor (a, b) in [(1.5")[0])
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.]); f2 = -f1
  for N in (3,4,5,6,7,8):
    ac, bc = C.caustic(mpf(a), mpf(b), N, 1); rows = []
    for kk in range(4):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), ac, bc, mpf(kk)*mpf('0.917')+mpf('0.05'), N); P = [np.array([float(p[0]),float(p[1])]) for p in Ps]
        Pp = tangents_outer(P, a, b); n = N
        t, pol, I, r = tl(P, f1); S = area(pol); mu = np.linalg.norm(pol[0]-f1)/t[0]; l = np.linalg.norm(f1-I)
        g = lambda x: (r*r - l*l + (mu*mu-1)*x*x)/(2*(r*r+x*x))
        G = 0.5*sum(r*(t[i]+t[(i+1)%n])*g(t[i])*g(t[(i+1)%n]) for i in range(n))
        Ap1 = area([inv(X, f1) for X in Pp]); Ap2 = area([inv(X, f2) for X in Pp]); Ad1 = area([inv(X, f1) for X in P])
        rows.append((abs(abs(Ap1)-abs(G)), Ap1/S, Ap1/Ad1, Ap1*Ap2))
    o = np.array(rows)
    print(a, N, "|A'd1|-|G| %.1e | A'd1/S ±%.1e | k806a A'd1/Ad1 %.10f ±%.1e | k904a %.10f ±%.1e" % (o[:,0].max(), np.ptp(o[:,1]), o[:,2].mean(), np.ptp(o[:,2]), o[:,3].mean(), np.ptp(o[:,3])))
