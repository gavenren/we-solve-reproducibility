# k813 (A_pol/A_dagger) and k814 (A_pol/A_dual): numerical check of the tangent-length formulas used in the proof
# (S = r sum t, A_dual = (8S/k - rH/k^2)/(8r^2), A_dagger = (1/2) sum h_i h_{i+1} r (t_i+t_{i+2})/k, up to sign)
# and of constancy of H/sum t, A_dagger/S and the two ratios (winding number one).
exec(open('screen.py').read().split("a, b = 1.5")[0])
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.])
  for N in (3,4,5,6,7,8):
    ac, bc = C.caustic(mpf(a), mpf(b), N, 1); rows = []
    for kk in range(4):
        Ps, _, _ = C.orbit(mpf(a), mpf(b), ac, bc, mpf(kk)*mpf('0.917')+mpf('0.05'), N)
        P = [np.array([float(p[0]), float(p[1])]) for p in Ps]
        Q = [inv(X, f1) for X in P]; pol = antiped(Q, f1); I, r, err = incircle_center(pol); O, R = circfit(pol)
        n = N; d = np.linalg.norm(O-I); cc = R*R-d*d-r*r; k = R*R-d*d; ex = (O-I)/d
        B = [foot(I, pol[i], pol[(i+1)%n]) for i in range(n)]; u = [(x-I)/r for x in B]
        t = [np.linalg.norm(pol[i]-B[i]) for i in range(n)]
        S = area(pol); Ad = area(Q); dual = [inv(X, I) for X in pol]; Adual = area(dual)
        H = sum((t[i-1]+t[(i+1)%n])*(t[i]+t[(i+2)%n])*(t[i]+t[(i+1)%n]) for i in range(n))
        Adual_f = (8*S/k - r*H/k**2)/(8*r*r)
        l = (f1-I)@ex
        h = [r - l*(t[i]*t[(i+1)%n]-cc)/(2*d*r) for i in range(n)]
        Ad_f = 0.5*sum(h[i]*h[(i+1)%n]*r*(t[i]+t[(i+2)%n])/k for i in range(n))
        rows.append((S, r*sum(t), Adual, Adual_f, Ad, Ad_f, H/sum(t), Ad_f/S, S/Ad, S/Adual))
    o = np.array(rows)
    print(a, N, "S-rSt %.1e Adual-f %.1e Ad-f %.1e | H/St %.10f ±%.1e  Ad/S ±%.1e | k813 S/Ad %.8f ±%.1e  k814 S/Adual %.8f ±%.1e" % (
      abs(o[:,0]-o[:,1]).max(), abs(abs(o[:,2])-abs(o[:,3])).max(), abs(abs(o[:,4])-abs(o[:,5])).max(), o[:,6].mean(), np.ptp(o[:,6]), np.ptp(o[:,7]), o[:,8].mean(), np.ptp(o[:,8]), o[:,9].mean(), np.ptp(o[:,9])))
