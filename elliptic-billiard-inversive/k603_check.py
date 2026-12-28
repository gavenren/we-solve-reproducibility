# k603: sum_i q*_{1,i} = sum_i q*_{2,i}. Checks sum q*_1 = mu sum t_{i+1}/(h_i h_{i+1}) (up to index shift),
# h_i = -(l/(2dr)) (p_i + q), and D = sum t_{i+1}(t_i t_{i+2} - q)/((p_i+q)(p_{i+1}+q)) = 0.
exec(open("k605_k606_check.py").read().split("\nfor (a, b) in [(1.5")[0])
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.]); f2 = -f1
  for N in (3,4,5,6,7,8):
    ac, bc = C.caustic(mpf(a), mpf(b), N, 1); rows = []
    for kk in range(4):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), ac, bc, mpf(kk)*mpf('0.917')+mpf('0.05'), N); P = [np.array([float(p[0]),float(p[1])]) for p in Ps]
        n = N; t, pol, I, r = tl(P, f1); O, R = circfit(pol); d = np.linalg.norm(O-I); ex = (O-I)/d
        k = R*R-d*d; cc = k-r*r; l = (f1-I)@ex; mu = np.linalg.norm(pol[0]-f1)/t[0]; q = np.sqrt(((R-d)**2-r*r)*((R+d)**2-r*r))
        T = lambda i: t[i % n]; pp = lambda i: T(i)*T(i+1); h = lambda i: r - l*(pp(i)-cc)/(2*d*r)
        s1 = sum(np.linalg.norm(X-f1) for X in antiped(P, f1)); s2 = sum(np.linalg.norm(X-f2) for X in antiped(P, f2))
        form = mu*sum(T(i+1)/(h(i)*h(i+1)) for i in range(n))
        hlin = max(abs(h(i) + l/(2*d*r)*(pp(i)+q)) for i in range(n))
        D = sum(T(i+1)*(T(i)*T(i+2)-q)/((pp(i)+q)*(pp(i+1)+q)) for i in range(n))
        rows.append((s1-s2, abs(abs(s1)-abs(form)), hlin, D, s1))
    o = np.array(rows)
    print(a, N, "s1-s2 %.1e | s1-formula %.1e | h linear err %.1e | D %.1e | s1 varies ±%.1e" % (np.abs(o[:,0]).max(), o[:,1].max(), o[:,2].max(), np.abs(o[:,3]).max(), np.ptp(o[:,4])))
