# 40 digits: is A_{1,pol} * A_{2,dual} constant for odd N (float screen suggested so)?  Also A_{1,pol} = area of I_{f1}(pedal of P wrt f1).
exec(open('/home/user/we-solve-reproducibility/elliptic-billiard-inversive/k815_k816_mp.py').read().split("a, b = mpf('1.5')")[0])
a, b = mpf('1.5'), mpf(1); c = sqrt(a*a - b*b); f1, f2 = (-c, mpf(0)), (c, mpf(0)); Op1, Op2 = (-c - c/b**2, mpf(0)), (c + c/b**2, mpf(0))
for N in (3, 5, 7, 4, 6):
    ac, bc = C.caustic(a, b, N, 1); out = []
    for k in range(4):
        s = mpf(k)*mpf('0.917') + mpf('0.05')
        P, _, _ = C.orbit(a, b, ac, bc, s, N); P = [(p[0], p[1]) for p in P]
        pol1 = antiped([inv(X, f1) for X in P], f1); pol2 = antiped([inv(X, f2) for X in P], f2)
        alt = area([inv(X, f1) for X in pedal(P, f1)])
        out.append((area(pol1)*area([inv(X, Op2) for X in pol2]), alt - area(pol1)))
    print(N, [nstr(o[0], 15) for o in out], "max |A(I(ped)) - A_pol| =", nstr(max(abs(o[1]) for o in out), 3))
