# Checks the exact identities of the k811 proof at one orbit per N: s2 = sum u_{i-1}.u_{i+1} equals the tangent-length
# formula, and sum w^2 = (N - s2)/(2 r^2). Columns: N, s2, formula, sum w^2, (N - s2)/(2 r^2).
exec(open('screen.py').read().split("a, b = 1.5")[0])
a, b = 1.7, 1.0; c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.])
for N in (4,5,6,7):
    ac, bc = C.caustic(mpf(a), mpf(b), N, 1)
    Ps, _, _ = C.orbit(mpf(a), mpf(b), ac, bc, mpf('0.3'), N)
    P = [np.array([float(p[0]), float(p[1])]) for p in Ps]
    pol = antiped([inv(X, f1) for X in P], f1); I, r, err = incircle_center(pol); O, R = circfit(pol)
    n = N; d = np.linalg.norm(O-I); cc = R*R - d*d - r*r
    # Tran labelling: A_i = pol[i], side A_i A_{i+1} touches at B_i
    B = [foot(I, pol[i], pol[(i+1)%n]) for i in range(n)]; u = [(x-I)/r for x in B]
    t = [np.linalg.norm(pol[i]-B[i]) for i in range(n)]
    s2 = sum(u[i-1]@u[(i+1)%n] for i in range(n))
    T = lambda m: sum(t[i]*t[(i+m)%n] for i in range(n))
    F4 = sum(t[i-1]*t[i]*t[(i+1)%n]*t[(i+2)%n] for i in range(n))
    form = (F4 - 2*cc*T(1) + n*cc*cc)/(4*d*d*r*r) + (2*T(2) - T(3) - T(1))/(4*d*d)
    dual = [inv(X, I) for X in pol]; w2 = sum(np.sum((dual[i]-dual[(i+1)%n])**2) for i in range(n))
    print(N, s2, form, w2, (n - s2)/(2*r*r))
