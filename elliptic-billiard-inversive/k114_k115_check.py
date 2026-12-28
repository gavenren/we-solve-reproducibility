# k114 (N = 2 mod 4: prod |P_i - f1| constant) and k115 (N = 0 mod 4: prod |P'_i - f1| constant).
# In tangent lengths of the bicentric polar polygon at f1:
#   |P_i - f1| = 1/h_i = 1/(H (p_i + q))                      (pole of the side A_i A_{i+1})
#   |P'_i - f1| = 2 sqrt(t^2 + r^2) / ((mu^2 - 1)(t^2 + q)),   t = t_{i+1}  (pole of the contact chord B_i B_{i+1})
# using r^2 - l^2 = (mu^2 - 1) q (checked with sympy below). Hence k114 <=> prod (p_i + q) constant and
# k115 <=> prod (t_i^2 + q) constant (prod (t_i^2 + r^2) = prod |I A_i|^2 is constant by Tran Cor. 7.2).
exec(open("k605_k606_check.py").read().split("\nfor (a, b) in [(1.5")[0])
import sympy as sp
d_, R_, r_ = sp.symbols('d R r', positive=True)
x0 = (d_**2 + R_**2 - r_**2)/(2*d_); xL = x0 - sp.sqrt(x0**2 - R_**2)
qq = sp.sqrt((R_**2 + d_**2 - r_**2)**2 - 4*R_**2*d_**2)
print("sympy: r^2 - l^2 - (mu^2-1) q with mu^2 = |OL|/d, l = d - |OL|:", sp.simplify(r_**2 - (d_ - xL)**2 - (xL/d_ - 1)*qq))
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.])
  for N in (3, 4, 5, 6, 7, 8, 10, 12, 14, 16):
    ac, bc = C.caustic(mpf(a), mpf(b), N, 1); rows = []
    for kk in range(5):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), ac, bc, mpf(kk)*mpf('0.617')+mpf('0.05'), N); P = [np.array([float(u[0]),float(u[1])]) for u in Ps]
        Pp = tangents_outer(P, a, b)
        t, pol, I, r = tl(P, f1); O, R = circfit(pol); d = np.linalg.norm(O-I); ex = (O-I)/d
        l = (f1-I)@ex; q = np.sqrt(((R-d)**2-r*r)*((R+d)**2-r*r)); H = -l/(2*d*r); mu = np.linalg.norm(pol[0]-f1)/t[0]
        T = lambda i: t[i % N]
        e1 = max(abs(u/v-1) for u, v in zip(sorted(np.linalg.norm(X-f1) for X in P), sorted(1/abs(H*(T(i)*T(i+1)+q)) for i in range(N))))  # compared as multisets
        dist = sorted(np.linalg.norm(X-f1) for X in Pp)
        form = sorted(2*np.sqrt(T(i+1)**2+r*r)/((mu*mu-1)*(T(i+1)**2+q)) for i in range(N))
        e2 = max(abs(u/v-1) for u, v in zip(dist, form))
        rows.append((e1, e2, abs((r*r-l*l)/((mu*mu-1)*q)-1), np.prod([np.linalg.norm(X-f1) for X in P]), np.prod([np.linalg.norm(X-f1) for X in Pp]),
                     np.prod([T(i)*T(i+1)+q for i in range(N)]), np.prod([T(i)**2+q for i in range(N)]), np.prod([T(i)**2+r*r for i in range(N)])))
    o = np.array(rows); rel = lambda c: np.ptp(o[:,c])/abs(o[:,c].mean())
    print(a, N, "formula errs %.1e %.1e %.1e | k114 prod|P-f| rel var %.1e | k115 prod|P'-f| rel var %.1e | prod(p+q) %.1e | prod(t^2+q) %.1e | prod(t^2+r^2) %.1e" % (
        o[:,0].max(), o[:,1].max(), o[:,2].max(), rel(3), rel(4), rel(5), rel(6), rel(7)))
