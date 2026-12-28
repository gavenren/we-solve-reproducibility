exec(open("k605_k606_check.py").read().split("\nfor (a, b) in [(1.5")[0])
# Checks the exact formulas Abar_2 = G_A(t)/(2 mu^4 q^3), Abar_2prime = G_A2(t)/(4 mu^2 (mu^2-1) q^3) (normalized columns = 1).
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.]); f2 = -f1
  for N in (3,4,5,6,7):
    ac, bc = C.caustic(mpf(a), mpf(b), N, 1); rows = []
    for kk in range(4):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), ac, bc, mpf(kk)*mpf('0.917')+mpf('0.05'), N); P=[np.array([float(p[0]),float(p[1])]) for p in Ps]
        Pp = tangents_outer(P, a, b); n = N
        t, pol, I, r = tl(P, f1); O, R = circfit(pol); d = np.linalg.norm(O-I); ex = (O-I)/d
        k = R*R-d*d; cc = k-r*r; q = np.sqrt(((R-d)**2-r*r)*((R+d)**2-r*r)); l = (f1-I)@ex
        mu = np.linalg.norm(pol[0]-f1)/t[0]
        a0 = r + l*cc/(2*d*r); b0 = l*q*q/(2*d*r)
        T = lambda i: t[i % n]; pp = lambda i: T(i)*T(i+1)
        GA = sum((T(i)+T(i+1))*(a0*pp(i) - b0) for i in range(n))
        GAp = sum((a0*pp(i)-b0)*(T(i+1)+T(i+2)) + (a0*pp(i+1)-b0)*(T(i)+T(i+1)) for i in range(n))
        Ab2 = area(pedal(P, f2)); Ap2 = area(pedal(Pp, f2))
        rows.append((Ab2/GA, Ap2/GAp, Ab2/GA*(2*mu**4*q**3), Ap2/GAp*(4*mu**2*(mu**2-1)*q**3), mu))
    o = np.array(rows)
    print(a, N, "Abar2/G_A ±%.1e  Abar'2/G_A' ±%.1e | normalized %.6f %.6f | mu %.6f" % (np.ptp(o[:,0]), np.ptp(o[:,1]), o[:,2].mean(), o[:,3].mean(), o[:,4].mean()))
