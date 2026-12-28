# k110 (even N: A*A'' constant). In tangent lengths of the polar polygon at f1, the contact polygon P'' (contact points
# of the orbit with the caustic) has area
#   A'' = (1/(mu^4 r)) sum_i (t_i+t_{i+1})(k + r^2 - p_i) / ((t_i^2+q)(t_{i+1}^2+q)),
# because P''_i is the pole of the tangent to the circumcircle at A_i, at distance mu^2 (t_i^2+q)/(2R) from f1
# (power of f1: R^2 - |O f1|^2 = mu^2 q), and the central angle of A_i A_{i+1} has sine (t_i+t_{i+1})(k+r^2-p_i)/(2 r R^2).
# Checks the formula, R^2-|OL|^2 = mu^2 q, A''/S (const for N = 0 mod 4), A''*S (const for N = 2 mod 4), A*A'' (even N),
# and the behaviour of the A'' function near Q+ (pole for N = 0 mod 4, zero for N = 2 mod 4).
exec(open("k605_k606_check.py").read().split("\nfor (a, b) in [(1.5")[0])
def contact(P, ac, bc):
    out = []
    for i in range(len(P)):
        U, V = P[i], P[(i+1) % len(P)]; dv = V-U; n = np.array([-dv[1], dv[0]]); n /= np.linalg.norm(n); cst = n@U
        out.append(np.array([ac*ac*n[0], bc*bc*n[1]])/cst)
    return out
def Msum(ts, k, r, q):
    n = len(ts); T = lambda i: ts[i % n]
    return sum((T(i)+T(i+1))*(k+r*r-T(i)*T(i+1))/((T(i)**2+q)*(T(i+1)**2+q)) for i in range(n))
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.])
  for N in (3, 4, 5, 6, 8, 10, 12, 14, 16):
    acm, bcm = C.caustic(mpf(a), mpf(b), N, 1); ac, bc = float(acm), float(bcm); rows = []
    for kk in range(5):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), acm, bcm, mpf(kk)*mpf('0.617')+mpf('0.05'), N); P = [np.array([float(u[0]),float(u[1])]) for u in Ps]
        t, pol, I, r = tl(P, f1); O, R = circfit(pol); d = np.linalg.norm(O-I); k = R*R-d*d
        q = np.sqrt(((R-d)**2-r*r)*((R+d)**2-r*r)); mu = np.linalg.norm(pol[0]-f1)/t[0]
        form = Msum(list(t), k, r, q)/(mu**4*r)
        App = area(contact(P, ac, bc)); S = area(pol); A = area(P)
        rows.append((abs(abs(form)/abs(App)-1), abs((R*R-np.linalg.norm(O-f1)**2)/(mu*mu*q)-1), App/S, App*S, A*App))
    o = np.array(rows); rel = lambda c: np.ptp(o[:,c])/abs(o[:,c].mean())
    print(a, N, "formula err %.1e | power err %.1e | A''/S %.1e | A''*S %.1e | k110 A*A'' %.10g rel var %.1e" % (o[:,0].max(), o[:,1].max(), rel(2), rel(3), o[:,4].mean(), rel(4)))
    if N % 2 == 0:
        out = []
        for X in (30., 300.):
            yy = np.roots([X*X+r*r, -2*k*X, r*r*X*X+q*q]); y0 = yy[np.argmin(abs(yy-1j*r))]
            ts = [complex(X), complex(y0)]
            for j in range(N-2): ts.append(2*k*ts[-1]/(ts[-1]**2+r*r)-ts[-2])
            out.append(abs(Msum(ts, k, r, q)))
        print("    near Q+: |sum M|(t0=30) = %.4g, (t0=300) = %.4g" % tuple(out))
