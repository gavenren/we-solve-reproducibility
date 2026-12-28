# Even-N billiard records: k804,a (N=0 mod 4: A*A_dagger const), k403,b (N=0 mod 4: pedal*antipedal at a focus const),
# k404 (N=2 mod 4: antipedal/pedal at a focus const), k607-k610 (even N: the f_1 and f_2 (anti)pedal areas of P, P', P''
# coincide, by the central symmetry P_{i+N/2} = -P_i).
#  (i) sympy: (1+mu^2) r^2 = (mu^2-1)(q+k) with mu^2 = |OL|/d, k = R^2-d^2 (used to show A has no pole at Q+);
#  (ii) A*S, A*A_dagger, pedal/S, pedal*antipedal, antipedal/pedal over the family;
#  (iii) near Q+ (t_0 -> infinity) the billiard-area function sum K_i tends to 0 for N = 0 mod 4;
#  (iv) the four f_1/f_2 ratios for k607-k610 and the central symmetry of P, P', P''.
exec(open("k605_k606_check.py").read().split("\nfor (a, b) in [(1.5")[0])
import sympy as sp
d_, R_, r_ = sp.symbols('d R r', positive=True)
x0 = (d_**2+R_**2-r_**2)/(2*d_); xL = x0-sp.sqrt(x0**2-R_**2)
qq = sp.sqrt((R_**2+d_**2-r_**2)**2-4*R_**2*d_**2); mu2 = xL/d_
print("(i) sympy (1+mu^2) r^2 - (mu^2-1)(q+k) =", sp.simplify((1+mu2)*r_**2-(mu2-1)*(qq+R_**2-d_**2)))
def Ksum(ts, mu, H, q):
    n = len(ts); T = lambda i: ts[i % n]
    return sum((T(i)+T(i+1))*((T(i)**2+T(i+1)**2)-mu*mu*(T(i)-T(i+1))**2)/(4*mu*mu*H*(T(i)*T(i+1)+q)*T(i)**2*T(i+1)**2) for i in range(n))
def contact(P, ac, bc):
    out = []
    for i in range(len(P)):
        U, V = P[i], P[(i+1) % len(P)]; dv = V-U; n = np.array([-dv[1], dv[0]]); n /= np.linalg.norm(n); cst = n@U
        out.append(np.array([ac*ac*n[0], bc*bc*n[1]])/cst)
    return out
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.]); f2 = -f1
  for N in (4, 5, 6, 8, 10, 12, 14, 16):
    acm, bcm = C.caustic(mpf(a), mpf(b), N, 1); ac, bc = float(acm), float(bcm); rows = []
    for kk in range(5):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), acm, bcm, mpf(kk)*mpf('0.617')+mpf('0.05'), N); P = [np.array([float(u[0]),float(u[1])]) for u in Ps]
        Pp = tangents_outer(P, a, b); Ppp = contact(P, ac, bc)
        t, pol, I, r = tl(P, f1); S = area(pol); A = area(P); Ad = area([inv(X, f1) for X in P])
        Aped = area(pedal(P, f1)); Aant = area(antiped(P, f1))
        rat = [area(antiped(P, f1))/area(antiped(P, f2)), area(antiped(Pp, f1))/area(antiped(Pp, f2)),
               area(pedal(Ppp, f1))/area(pedal(Ppp, f2)), area(antiped(Ppp, f1))/area(antiped(Ppp, f2))]
        sym = max(np.linalg.norm(W[(i+N//2) % N]+W[i]) for W in (P, Pp, Ppp) for i in range(N)) if N % 2 == 0 else float('nan')
        rows.append([A*S, A*Ad, Aped/S, Aped*Aant, Aant/Aped] + [abs(x-1) for x in rat] + [sym])
    o = np.array(rows); rel = lambda c: np.ptp(o[:,c])/abs(o[:,c].mean())
    print(a, N, "(ii) A*S %.1e | k804a A*Ad %.1e | ped/S %.1e | k403b ped*ant %.1e | k404 ant/ped %.1e | (iv) k607-610 |ratio-1| %.1e %.1e %.1e %.1e | sym %.1e" % (
        rel(0), rel(1), rel(2), rel(3), rel(4), o[:,5].max(), o[:,6].max(), o[:,7].max(), o[:,8].max(), o[:,9].max()))
    if N % 4 == 0:
        O, R = circfit(pol); d = np.linalg.norm(O-I); ex = (O-I)/d; k = R*R-d*d
        l = (f1-I)@ex; q = np.sqrt(((R-d)**2-r*r)*((R+d)**2-r*r)); H = -l/(2*d*r); mu = np.linalg.norm(pol[0]-f1)/t[0]
        out = []
        for X in (30., 300.):
            yy = np.roots([X*X+r*r, -2*k*X, r*r*X*X+q*q]); y0 = yy[np.argmin(abs(yy-1j*r))]
            ts = [complex(X), complex(y0)]
            for j in range(N-2): ts.append(2*k*ts[-1]/(ts[-1]**2+r*r)-ts[-2])
            out.append(abs(Ksum(ts, mu, H, q)))
        print("    (iii) near Q+: |sum K|(t0=30) = %.3g, (t0=300) = %.3g" % tuple(out))
