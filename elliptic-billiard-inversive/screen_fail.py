# Follow-up on screen_all.py failures: absolute values and alternative readings.
exec(open('/home/user/we-solve-reproducibility/elliptic-billiard-inversive/screen_all.py').read().split("Q = {}")[0])
def orbits(N, K=6):
    ac, bc = C.caustic(mpf(a), mpf(b), N, 1); out = []
    for k in range(K):
        s = mpf(k)*mpf('0.917') + mpf('0.05')
        Ps, _, _ = C.orbit(mpf(a), mpf(b), ac, bc, s, N); P = [np.array([float(p[0]), float(p[1])]) for p in Ps]
        out.append((P, outer(P), inner(P, float(ac), float(bc))))
    return out
tests = {
 'k111 A\'A\'\'': (lambda P, P1, P2: S(P1)*S(P2), (4, 6, 8)),
 'alt A\'/A\'\'': (lambda P, P1, P2: S(P1)/S(P2), (4, 6, 8)),
 'k401 A\'A*_M1': (lambda P, P1, P2: S(P1)*S(ant(P, M1)), (6, 10)),
 'alt A A*_M1': (lambda P, P1, P2: S(P)*S(ant(P, M1)), (6, 10)),
 'alt A/A*_M1': (lambda P, P1, P2: S(P)/S(ant(P, M1)), (4, 6, 8, 10)),
 'k402 A\'/A*_M1': (lambda P, P1, P2: S(P1)/S(ant(P, M1)), (4, 8)),
 'alt A\'/A*_M1 via ant(P\')': (lambda P, P1, P2: S(P1)/S(ant(P1, M1)), (4, 8)),
 'alt A\'A*_M1 via ant(P\')': (lambda P, P1, P2: S(P1)*S(ant(P1, M1)), (6, 10)),
 'k405 C0(ant_O P)': (lambda P, P1, P2: np.mean(ant(P, O), 0), (4, 6)),
 'k405 C0(ant_f1 P)': (lambda P, P1, P2: np.mean(ant(P, f1), 0), (4, 6)),
 'k407 C0(ant_f1 P\')': (lambda P, P1, P2: np.mean(ant(P1, f1), 0), (4, 6)),
 'k606 Abar1/Abar2': (lambda P, P1, P2: S(ped(P, f1))/S(ped(P, f2)), (3, 5)),
 'k606 Abar\'1/Abar\'2': (lambda P, P1, P2: S(ped(P1, f1))/S(ped(P1, f2)), (3, 5)),
 'k606 difference of the two ratios': (lambda P, P1, P2: S(ped(P, f1))/S(ped(P, f2)) - S(ped(P1, f1))/S(ped(P1, f2)), (3, 5, 7)),
}
cache = {}
for name, (fn, Ns) in tests.items():
    for N in Ns:
        if N not in cache: cache[N] = orbits(N)
        vals = [np.round(np.atleast_1d(fn(*o)), 10) for o in cache[N]]
        print(f"{name:32s} N={N}: " + "; ".join(",".join(f"{x:.10g}" for x in v) for v in vals))
print("--- k401/k402 at special points M = O, f1 and at a second ellipse a/b = 2 (M = M1)")
for M, mn in ((O, 'O'), (f1, 'f1')):
    for name, fn, Ns in (('k401 A\'A*_M', lambda P, P1, P2, M=M: S(P1)*S(ant(P, M)), (6, 10)), ('k402 A\'/A*_M', lambda P, P1, P2, M=M: S(P1)/S(ant(P, M)), (4, 8))):
        for N in Ns:
            vals = [fn(*o) for o in cache[N]]; print(f"{name} M={mn} N={N}: " + "; ".join(f"{v:.10g}" for v in vals))
a, b = 2.0, 1.0; c = np.sqrt(3.0); f1, f2 = np.array([c, 0.]), np.array([-c, 0.])
for N in (6, 4):
    os_ = orbits(N)
    fn = (lambda P, P1, P2: S(P1)*S(ant(P, M1))) if N == 6 else (lambda P, P1, P2: S(P1)/S(ant(P, M1)))
    print(f"a/b=2 {'k401' if N == 6 else 'k402'} M1 N={N}: " + "; ".join(f"{fn(*o):.10g}" for o in os_))
    print(f"a/b=2 k111 A'A'' N={N}: " + "; ".join(f"{S(o[1])*S(o[2]):.10g}" for o in os_) + " | A'/A'': " + "; ".join(f"{S(o[1])/S(o[2]):.10g}" for o in os_[:3]))
os_ = orbits(3)
print("a/b=2 k606 N=3 Abar1/Abar2: " + "; ".join(f"{S(ped(o[0], f1))/S(ped(o[0], f2)):.10g}" for o in os_) + " | Abar'1/Abar'2: " + "; ".join(f"{S(ped(o[1], f1))/S(ped(o[1], f2)):.10g}" for o in os_))
