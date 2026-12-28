# k405 / k407 at M = f_1 (even N): numerical checks of the tangent-length model used in k405_flint.py / k407_flint.py.
#  (1) antipedal vertices of P from L = f_1: L + v_i, v_i solving v.u_{i-1} = 1/h_{i-1}, v.u_i = 1/h_i (h_i = nu (p_i+q)/2);
#  (2) antipedal vertices of P' from L: L + w_i, w_i solving v.a_i = |a_i|^2/g_i, v.a_{i+1} = |a_{i+1}|^2/g_{i+1},
#      a_i = (u_{i-1}+u_i)/(1+u_{i-1}.u_i), |a_i|^2 = 1+t_i^2, g_i = 1 - L.a_i = nu (t_i^2+q)/2;
#  (3) the decompositions sum v = sum c_j/h_j and sum w = sum e_j/g_j, and det(a_i, a_{i+1}) = t_i + t_{i+1};
#  (4) C_0(ant_{f1}(P)) and C_0(ant_{f1}(P')) are constant (N = 4..16, two ellipses), and equal.
# Model frame: origin I, x-axis towards O, r = 1 (lengths of the bicentric picture divided by r); P, P' are the polar
# reciprocals in the unit circle at L, so the model reproduces them up to the similarity x -> r*x... (we compare after
# mapping the real configuration to the model frame).
exec(open("k605_k606_check.py").read().split("\nfor (a, b) in [(1.5")[0])
exec(open("k601_k602_k903_check.py").read().split("\nfor (a, b) in [(1.5")[0].split("\n",4)[4])
def antiped_(P, M):
    n = len(P); V = []
    for i in range(n):
        A1 = P[i]-M; A2 = P[(i+1) % n]-M
        V.append(np.linalg.solve(np.array([A1, A2]), np.array([A1@P[i], A2@P[(i+1) % n]])))
    return V
def model(s, dd, nu):
    n = len(s); c = dd*dd*nu + 1/nu; q = 1/nu - dd*dd*nu
    U = [np.array([(s[i]*s[(i+1) % n]-c)/(2*dd), (s[i]-s[(i+1) % n])/(2*dd)]) for i in range(n)]
    h = [nu*(s[i]*s[(i+1) % n]+q)/2 for i in range(n)]
    V = [np.linalg.solve(np.array([U[i-1], U[i]]), np.array([1/h[i-1], 1/h[i]])) for i in range(n)]
    Aa = [(U[i-1]+U[i])/(1+U[i-1]@U[i]) for i in range(n)]
    g = [nu*(s[i]**2+q)/2 for i in range(n)]
    W = [np.linalg.solve(np.array([Aa[i], Aa[(i+1) % n]]), np.array([Aa[i]@Aa[i]/g[i], Aa[(i+1) % n]@Aa[(i+1) % n]/g[(i+1) % n]])) for i in range(n)]
    # decompositions
    J = lambda x: np.array([-x[1], x[0]]); cr = lambda x, y: x[0]*y[1]-x[1]*y[0]
    cs = [J(U[j-1])/cr(U[j-1], U[j]) - J(U[(j+1) % n])/cr(U[j], U[(j+1) % n]) for j in range(n)]
    es = [Aa[j]@Aa[j]*(J(Aa[(j+1) % n])*0 + (np.array([Aa[(j+1) % n][1], -Aa[(j+1) % n][0]])/cr(Aa[j], Aa[(j+1) % n]) - np.array([Aa[j-1][1], -Aa[j-1][0]])/cr(Aa[j-1], Aa[j]))) for j in range(n)]
    dec1 = np.linalg.norm(sum(V) - sum(cs[j]/h[j] for j in range(n)))
    dec2 = np.linalg.norm(sum(W) - sum(es[j]/g[j] for j in range(n)))
    det = max(abs(cr(Aa[i], Aa[(i+1) % n]) - (s[i]+s[(i+1) % n])) for i in range(n))
    asq = max(abs(Aa[i]@Aa[i] - 1 - s[i]**2) for i in range(n))
    return V, W, dec1, dec2, det, asq
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.])
  for N in (4, 6, 8, 10, 12, 14, 16):
    acm, bcm = C.caustic(mpf(a), mpf(b), N, 1); rows = []; err = 0
    for kk in range(5):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), acm, bcm, mpf(kk)*mpf('0.517')+mpf('0.05'), N); P = [np.array([float(u[0]), float(u[1])]) for u in Ps]
        Pp = tangents_outer(P, a, b)
        C1 = np.mean(antiped_(P, f1), axis=0); C2 = np.mean(antiped_(Pp, f1), axis=0)
        rows.append(np.concatenate([C1, C2]))
        if N >= 6:
            t, pol, I, r = tl(P, f1); O, R = circfit(pol); d = np.linalg.norm(O-I); nu = np.linalg.norm(f1-O)/d - 1
            ex = (O-I)/d; ey = np.array([-ex[1], ex[0]])
            V, W, dec1, dec2, det, asq = model(t/r, d/r, nu)
            # real antipedal vertices in the model frame: X -> ((X-L).ex, (X-L).ey) * r  (polar reciprocity scales by 1/r)
            toM = lambda X: np.array([(X-f1)@ex, (X-f1)@ey])*r
            rv = antiped_(P, f1); rw = antiped_(Pp, f1)
            e1 = min(max(np.linalg.norm(toM(rv[(i+sh) % N]) - V[i]) for i in range(N)) for sh in range(N))
            e2 = min(max(np.linalg.norm(toM(rw[(i+sh) % N]) - W[i]) for i in range(N)) for sh in range(N))
            err = max(err, e1, e2, dec1, dec2, det, asq)
    o = np.array(rows)
    print("%.1f N=%2d | C0(ant P) %s spread %.1e | C0(ant P') spread %.1e | |C0(ant P)-C0(ant P')| %.1e | model err %.1e" % (
        a, N, np.round(o[:,:2].mean(0), 9), np.ptp(o[:,:2], 0).max(), np.ptp(o[:,2:], 0).max(), np.abs(o[:,:2]-o[:,2:]).max(), err))
