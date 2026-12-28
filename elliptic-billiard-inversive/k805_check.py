# k805 (N = 2 mod 4: A / A_j^dagger constant). In tangent lengths of the bicentric polar polygon at f1:
#   A = sum_i K_i,  K_i = (x+y)((x^2+y^2) - mu^2 (x-y)^2) / (4 mu^2 h_i x^2 y^2),  x = t_i, y = t_{i+1},
# with h_i = H (p_i + q). The kite term is simplified with sympy below. Checks the formula, A/S, and A/A_dagger.
exec(open("k605_k606_check.py").read().split("\nfor (a, b) in [(1.5")[0])
import sympy as sp
x, y, m, hh = sp.symbols('x y mu h')
c = (m**2*(x**2+y**2)-(x+y)**2)/(2*m**2*x*y); s = (x+y)*hh/(m**2*x*y)
Kk = (2/(m**2*x*y) - (1/(m**2*x**2)+1/(m**2*y**2))*c)/(2*s)
print("sympy kite term:", sp.factor(sp.simplify(Kk)))
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.])
  for N in (3, 4, 5, 6, 8, 10, 12, 14, 16):
    ac, bc = C.caustic(mpf(a), mpf(b), N, 1); rows = []
    for kk in range(5):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), ac, bc, mpf(kk)*mpf('0.617')+mpf('0.05'), N); P = [np.array([float(u[0]),float(u[1])]) for u in Ps]
        t, pol, I, r = tl(P, f1); O, R = circfit(pol); d = np.linalg.norm(O-I); ex = (O-I)/d
        l = (f1-I)@ex; q = np.sqrt(((R-d)**2-r*r)*((R+d)**2-r*r)); H = -l/(2*d*r); mu = np.linalg.norm(pol[0]-f1)/t[0]
        T = lambda i: t[i % N]
        form = sum((T(i)+T(i+1))*((T(i)**2+T(i+1)**2) - mu*mu*(T(i)-T(i+1))**2)/(4*mu*mu*H*(T(i)*T(i+1)+q)*T(i)**2*T(i+1)**2) for i in range(N))
        A = area(P); S = area(pol); Ad = area([inv(X, f1) for X in P])
        rows.append((abs(abs(form)/abs(A)-1), A/S, A/Ad))
    o = np.array(rows)
    print(a, N, "formula rel err %.1e | A/S rel var %.1e | k805 A/A_dagger %.10g rel var %.1e" % (o[:,0].max(), np.ptp(o[:,1])/abs(o[:,1].mean()), o[:,2].mean(), np.ptp(o[:,2])/abs(o[:,2].mean())))
