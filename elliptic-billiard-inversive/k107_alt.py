# k107/k108 follow-up: record reading vs alternatives (angles of P' instead of P; cos instead of sin).
exec(open('/home/user/we-solve-reproducibility/elliptic-billiard-inversive/screen_all2.py').read().rsplit('\ntests = {', 1)[0])
alts = {
 'rec (A\'/A) prod sin(th/2)': lambda P, P1, P2: S(P1)/S(P)*np.prod(np.sin(angles(P)/2)),
 '(A\'/A) prod sin(th\'/2)': lambda P, P1, P2: S(P1)/S(P)*np.prod(np.sin(angles(P1)/2)),
 '(A\'/A) prod cos(th\'/2)': lambda P, P1, P2: S(P1)/S(P)*np.prod(np.cos(angles(P1)/2)),
 '(A\'/A) prod cos(th/2)': lambda P, P1, P2: S(P1)/S(P)*np.prod(np.cos(angles(P)/2)),
 '(A\'/A)/prod sin(th/2)': lambda P, P1, P2: S(P1)/S(P)/np.prod(np.sin(angles(P)/2)),
 'prod sin(th/2) alone': lambda P, P1, P2: np.prod(np.sin(angles(P)/2)),
 'A\'/A alone': lambda P, P1, P2: S(P1)/S(P),
}
for N in (3, 4, 6, 8):
    os_ = orbits(N)
    for k, fn in alts.items():
        v = np.array([fn(*o) for o in os_]); print(f"N={N} {k:30s} mean {v.mean():.10g} spread {np.ptp(v):.1e}")
print("--- larger N and a/b = 2")
for N in (10, 12):
    os_ = orbits(N)
    for k in ('rec (A\'/A) prod sin(th/2)', '(A\'/A)/prod sin(th/2)'):
        v = np.array([alts[k](*o) for o in os_]); print(f"N={N} {k:30s} mean {v.mean():.10g} spread {np.ptp(v):.1e}")
a, b = 2.0, 1.0; c = np.sqrt(3.0); f1, f2 = np.array([c, 0.]), np.array([-c, 0.])
for N in (4, 6, 8):
    os_ = orbits(N)
    for k in ('rec (A\'/A) prod sin(th/2)', '(A\'/A)/prod sin(th/2)'):
        v = np.array([alts[k](*o) for o in os_]); print(f"a/b=2 N={N} {k:30s} mean {v.mean():.10g} spread {np.ptp(v):.1e}")
