# k307: C_2(ped_M(P')) constant for even N and every fixed M. Checks
#  (1) the tangent-length model used in k307_poles_flint.py: contact points B_i = I + r(cos th_i, sin th_i) with
#      cos th_i = (t_i t_{i+1} - c)/(2dr), sin th_i = (t_i - t_{i+1})/(2d) in the frame (origin I, O on the +x axis),
#      |LB_i|^2 = nu t_i t_{i+1} with L = (-d nu, 0), q = r^2/nu - d^2 nu, t_{i+N/2} t_i = q;
#  (2) the model moment T(m) and area A(m) over sum t are constant (N = 6, 8, 10);
#  (3) the record: C_2(ped_M(P')) constant for N = 4..14, two ellipses, four points M;
#  (4) N = 4: P' is a rectangle and C_2(ped_M(P')) = M/3.
exec(open("k605_k606_check.py").read().split("\nfor (a, b) in [(1.5")[0])
exec(open("k601_k602_k903_check.py").read().split("\nfor (a, b) in [(1.5")[0].split("\n",4)[4])
def pedal(R, M):
    n = len(R); H = []
    for i in range(n):
        A_, B_ = R[i], R[(i+1) % n]; dd = B_-A_; H.append(A_ + np.dot(M-A_, dd)/np.dot(dd, dd)*dd)
    return H
def C2(H):
    n = len(H); A = 0; T = np.zeros(2)
    for i in range(n):
        x, y = H[i], H[(i+1) % n]; cr = x[0]*y[1]-x[1]*y[0]; A += cr/2; T += cr*(x+y)
    return T/(6*A)
def model_AT(t, r, d, nu, m):
    c = d*d*nu + r*r/nu; l = -d*nu; n = len(t); A = 0; T = np.zeros(2); bs = []
    for i in range(n):
        x, y = t[i], t[(i+1) % n]; bs.append(np.array([r*(x*y-c)/(2*d*r) - l, r*(x-y)/(2*d)]))
    for i in range(n):
        b0, b1 = bs[i], bs[(i+1) % n]; n0 = b0@b0; n1 = b1@b1; cr = b0[0]*b1[1]-b0[1]*b1[0]; g0 = 1-b0@m; g1 = 1-b1@m
        A += 0.5*cr*g0*g1/(n0*n1); T += cr*g0*g1/(n0*n1)*(g0*b0/n0 + g1*b1/n1)
    return A, T, bs
Ms = [np.array([0.37, -0.81]), np.array([2.0, 1.3]), np.array([-0.2, 0.05]), np.array([5.0, -3.0])]
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.])
  for N in (4, 6, 8, 10, 12, 14):
    acm, bcm = C.caustic(mpf(a), mpf(b), N, 1); rows = []; mrows = []; e_model = 0; rect = 0; n4 = 0
    for kk in range(6):
        Ps, _, _ = C.orbit(mpf(a), mpf(b), acm, bcm, mpf(kk)*mpf('0.517')+mpf('0.05'), N); P = [np.array([float(u[0]), float(u[1])]) for u in Ps]
        Pp = tangents_outer(P, a, b)
        rows.append(np.concatenate([C2(pedal(Pp, M)) for M in Ms]))
        if N == 4:
            for i in range(4):
                u = Pp[i-1]-Pp[i]; v = Pp[(i+1) % 4]-Pp[i]; rect = max(rect, abs(u@v)/np.linalg.norm(u)/np.linalg.norm(v))
            n4 = max(n4, max(np.linalg.norm(C2(pedal(Pp, M)) - M/3) for M in Ms))
            continue
        t, pol, I, r = tl(P, f1); O, R = circfit(pol); d = np.linalg.norm(O-I); nu = np.linalg.norm(f1-O)/d - 1
        qq = np.sqrt(((R-d)**2-r*r)*((R+d)**2-r*r)); ex = (O-I)/d; ey = np.array([-ex[1], ex[0]])
        Bs = [foot(I, pol[i], pol[(i+1) % N]) for i in range(N)]
        _, _, bs = model_AT(t, r, d, nu, np.zeros(2))
        e_model = max(e_model, max(np.linalg.norm(np.array([(Bs[i]-I)@ex, (Bs[i]-I)@ey]) - (bs[i]+np.array([-d*nu, 0]))) for i in range(N)),
                      max(abs(np.linalg.norm(Bs[i]-f1)**2 - nu*t[i]*t[(i+1) % N]) for i in range(N)), abs(qq-(r*r/nu-d*d*nu)),
                      max(abs(t[i]*t[(i+N//2) % N]-qq) for i in range(N)))
        vals = []
        for m in Ms:
            A_, T_, _ = model_AT(t, r, d, nu, m); vals += [A_/sum(t), T_[0]/sum(t), T_[1]/sum(t)]
        mrows.append(vals)
    o = np.array(rows); spread = np.max(np.ptp(o, axis=0))
    msg = "%.1f N=%2d | C_2(ped_M(P')) max spread over family (4 points M) %.1e" % (a, N, spread)
    if N == 4: msg += " | N=4: P' rectangle (max |cos angle| %.1e), |C_2 - M/3| %.1e" % (rect, n4)
    else:
        mo = np.array(mrows); msg += " | model err %.1e | model A/sum t, T/sum t spread %.1e" % (e_model, np.max(np.ptp(mo, axis=0)/np.abs(mo.mean(axis=0))))
    print(msg)
