# k803: sum of cosines of the internal angles of P_j^dagger. Checks the tangent-length formula
# cos theta_i = [((1+mu^2) t_i + (1-mu^2) t_{i-1}) ((1+mu^2) t_{i+1} + (1-mu^2) t_{i+2}) - 4 h_{i-1} h_{i+1}] / (4 mu^2 t_i t_{i+1}),
# h_i = r - l (t_i t_{i+1} - c)/(2 d r) (distance from f_1 to side i of the bicentric polar polygon), and constancy (N != 4).
exec(open("k605_k606_check.py").read().split("\nfor (a, b) in [(1.5")[0])
def cosang(W):
    n = len(W); out = []
    for i in range(n):
        u = W[i-1]-W[i]; v = W[(i+1)%n]-W[i]; out.append(u@v/np.linalg.norm(u)/np.linalg.norm(v))
    return out
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.])
  for N in (3,4,5,6,7,8):
    ac, bc = C.caustic(mpf(a), mpf(b), N, 1); rows = []
    for kk in range(4):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), ac, bc, mpf(kk)*mpf('0.917')+mpf('0.05'), N); P = [np.array([float(p[0]),float(p[1])]) for p in Ps]
        n = N; t, pol, I, r = tl(P, f1); O, R = circfit(pol); d = np.linalg.norm(O-I); ex = (O-I)/d
        k = R*R-d*d; cc = k-r*r; l = (f1-I)@ex; mu = np.linalg.norm(pol[0]-f1)/t[0]
        T = lambda i: t[i % n]; h = lambda i: r - l*(T(i)*T(i+1)-cc)/(2*d*r)
        form = [(((1+mu*mu)*T(i)+(1-mu*mu)*T(i-1))*((1+mu*mu)*T(i+1)+(1-mu*mu)*T(i+2)) - 4*h(i-1)*h(i+1))/(4*mu*mu*T(i)*T(i+1)) for i in range(n)]
        V = [inv(X, f1) for X in P]; cs = cosang(V)
        # match: V_i is the foot on side i of pol (side between pol[i], pol[i+1]); find the index shift that matches
        best = min(range(n), key=lambda s: sum(abs(cs[(i+s)%n]-form[i]) for i in range(n)))
        err = max(abs(cs[(i+best)%n]-form[i]) for i in range(n))
        rows.append((sum(cs), err))
    o = np.array(rows)
    print(a, N, "sum cos %.12f ±%.1e | formula err %.1e" % (o[:,0].mean(), np.ptp(o[:,0]), o[:,1].max()))
