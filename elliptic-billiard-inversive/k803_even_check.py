# k803, even N: the r = 1 model used in k803_even_flint.py (mu^2 = 1 + nu, h_i = nu (t_i t_{i+1} + q)/2,
# c = d^2 nu + 1/nu, q = 1/nu - d^2 nu, after scaling the bicentric polygon to r = 1) reproduces sum cos theta^dagger_i,
# and the sum is constant for N = 6..16 (and not for N = 4).
exec(open("k803_check.py").read().split("\nfor (a, b) in [(1.5")[0])
exec(open("k601_k602_k903_check.py").read().split("\nfor (a, b) in [(1.5")[0].split("\n",4)[4])
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.])
  for N in (4, 6, 8, 10, 12, 14, 16):
    ac, bc = C.caustic(mpf(a), mpf(b), N, 1); rows = []
    for kk in range(5):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), ac, bc, mpf(kk)*mpf('0.917')+mpf('0.05'), N); P = [np.array([float(p[0]),float(p[1])]) for p in Ps]
        t, pol, I, r = tl(P, f1); O, R = circfit(pol); d = np.linalg.norm(O-I)
        nu = np.linalg.norm(f1-O)/d - 1; s = t/r; dd = d/r; q = 1/nu - dd*dd*nu
        T = lambda i: s[i % N]; h = lambda i: nu*(T(i)*T(i+1)+q)/2; ap = 2+nu; am = -nu
        F = sum(((ap*T(i)+am*T(i-1))*(ap*T(i+1)+am*T(i+2)) - 4*h(i-1)*h(i+1))/(T(i)*T(i+1)) for i in range(N))/(4*(1+nu))
        cs = sum(cosang([inv(X, f1) for X in P]))
        rows.append((cs, abs(F-cs)))
    o = np.array(rows)
    print(a, N, "sum cos %.12f  spread %.1e | r=1 model err %.1e" % (o[:,0].mean(), np.ptp(o[:,0]), o[:,1].max()))
