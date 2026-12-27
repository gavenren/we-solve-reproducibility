# Variants for k815/k816: which reading (if any) of A^dagger_{j,ped} and A_{j,dual} gives an invariant?
exec(open('/home/user/we-solve-reproducibility/elliptic-billiard-inversive/screen.py').read().split("a, b = 1.5, 1.0")[0])
a, b = 1.5, 1.0; c = np.sqrt(a*a - b*b); F1, F2 = np.array([-c, 0.]), np.array([c, 0.])
def dual_of(P, f):
    Q = [inv(X, f) for X in P]; pol = antiped(Q, f); cen, r, err = incircle_center(pol); return area([inv(X, cen) for X in pol])
for N, tau in [(3,1),(4,1),(5,1),(6,1),(7,1)]:
    ac, bc = C.caustic(mpf(a), mpf(b), N, tau); R = {}
    for k in range(5):
        s = mpf(k)*mpf('0.917') + mpf('0.05')
        Ps, _, _ = C.orbit(mpf(a), mpf(b), ac, bc, s, N); P = [np.array([float(p[0]), float(p[1])]) for p in Ps]
        Q1 = [inv(X, F1) for X in P]; Q2 = [inv(X, F2) for X in P]
        peds = {'ped(P1dag,f1)': area(pedal(Q1, F1)), 'ped(P1dag,f2)': area(pedal(Q1, F2)), 'ped(P2dag,f1)': area(pedal(Q2, F1)),
                'inv_f1(ped(P,f1))': area([inv(X, F1) for X in pedal(P, F1)])}
        duals = {'dual1': dual_of(P, F1), 'dual2': dual_of(P, F2)}
        for pk, pv in peds.items():
            for dk, dv in duals.items():
                R.setdefault(f"{pk}*{dk}", []).append(pv*dv); R.setdefault(f"{pk}/{dk}", []).append(pv/dv)
    good = [k for k, v in R.items() if np.ptp(v) < 1e-9*max(1, abs(np.mean(v)))]
    print(f"N={N}: invariant combos: {good}")
