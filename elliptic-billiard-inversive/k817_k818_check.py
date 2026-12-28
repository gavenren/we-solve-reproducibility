# k817 (N = 0 mod 4: A_dagger * A_ant constant) and k818 (N = 2 mod 4: A_dagger / A_ant constant).
# Checks, at the focus f1 (polar polygon = bicentric polygon with tangent lengths t_i, incircle radius r,
# h_i = -(l/(2dr))(p_i+q), p_i = t_i t_{i+1}):
#  (1) A_ant = (1/(4 r H^2)) sum_i F_i with H = -l/(2dr) and
#      F_i = [2(t^2+r^2)/((p_i+q)(p_{i+1}+q)) + (t^2-r^2)(1/(p_i+q)^2+1/(p_{i+1}+q)^2)]/t,  t = t_{i+1};
#  (2) t_i t_{i+N/2} = q for even N;
#  (3) A_dagger / S constant (S = polar area), A_ant/S constant for N = 2 mod 4, A_ant*S constant for N = 0 mod 4;
#  (4) the 1/(p+q)^2 coefficient after pairing index j with j+N/2 is divisible by (p+q) (sympy);
#  (5) near Q+ (t_0 -> infinity) sum F grows like t_0 for N = 2 mod 4 and tends to 0 for N = 0 mod 4.
exec(open("k605_k606_check.py").read().split("\nfor (a, b) in [(1.5")[0])
import sympy as sp
x, y, q_, r_ = sp.symbols('x y q r')
p = x*y
D1 = (x**2 - r_**2)/x + (y**2 - r_**2)/y
D1c = D1.subs({x: q_/x, y: q_/y}, simultaneous=True)
Psi = sp.together(D1 + p**2*D1c/q_**2)
print("(4) Psi/(x+y)/(xy+q) =", sp.factor(sp.cancel(Psi/((x+y)*(p+q_)))))

def SF(ts, r, q):
    n = len(ts); T = lambda i: ts[i % n]; pp = lambda i: T(i)*T(i+1)
    return sum((2*(T(i+1)**2+r*r)/((pp(i)+q)*(pp(i+1)+q)) + (T(i+1)**2-r*r)*(1/(pp(i)+q)**2+1/(pp(i+1)+q)**2))/T(i+1) for i in range(n))
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.])
  for N in (4, 5, 6, 8, 10, 12, 14, 16):
    ac, bc = C.caustic(mpf(a), mpf(b), N, 1); rows = []
    for kk in range(5):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), ac, bc, mpf(kk)*mpf('0.617')+mpf('0.05'), N); P = [np.array([float(u[0]),float(u[1])]) for u in Ps]
        t, pol, I, r = tl(P, f1); O, R = circfit(pol); d = np.linalg.norm(O-I); ex = (O-I)/d
        k = R*R-d*d; l = (f1-I)@ex; q = np.sqrt(((R-d)**2-r*r)*((R+d)**2-r*r)); H = -l/(2*d*r)
        S = area(pol); Aant = area(antiped(P, f1)); Ad = area([inv(X, f1) for X in P])
        form = SF(list(t), r, q)/(4*r*H*H)
        conj = max(abs(t[i]*t[(i+N//2) % N]/q-1) for i in range(N)) if N % 2 == 0 else float('nan')
        rows.append((abs(Aant-form)/abs(Aant), conj, Ad/S, Aant/S, Aant*S, Ad*Aant, Ad/Aant))
    o = np.array(rows)
    print(a, N, "(1) rel err %.1e | (2) %.1e | Ad/S ±%.1e | Aant/S ±%.1e | Aant*S ±%.1e | k817 Ad*Aant %.10g ±%.1e | k818 Ad/Aant %.10g ±%.1e" % (
        o[:,0].max(), o[:,1].max(), np.ptp(o[:,2]), np.ptp(o[:,3]), np.ptp(o[:,4]), o[:,5].mean(), np.ptp(o[:,5]), o[:,6].mean(), np.ptp(o[:,6])))
    if N % 2 == 0:
        def seq(t0, t1, n):
            ts = [t0, t1]
            for j in range(n-2): ts.append(2*k*ts[-1]/(ts[-1]**2+r*r)-ts[-2])
            return ts
        out = []
        for X in (30., 300.):
            yy = np.roots([X*X+r*r, -2*k*X, r*r*X*X+q*q]); y0 = yy[np.argmin(abs(yy-1j*r))]
            ts = seq(complex(X), complex(y0), N); out.append(SF(ts, r, q))
        print("    (5) near Q+: sumF(t0=30) = %.4g, sumF(t0=300) = %.4g" % (abs(out[0]), abs(out[1])))
