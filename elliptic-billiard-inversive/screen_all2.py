# Second batch of the float screen (record definitions): k107, k108, k120, k501-k503, k701-k703, k803, k807-k810.
exec(open('/home/user/we-solve-reproducibility/elliptic-billiard-inversive/screen_fail.py').read().split("tests = {")[0])
def angles(W):
    n = len(W); out = []
    for i in range(n):
        u, v = W[i-1] - W[i], W[(i+1)%n] - W[i]; out.append(np.arccos(np.clip(u@v/np.linalg.norm(u)/np.linalg.norm(v), -1, 1)))
    return np.array(out)
def K(W): th = angles(W); w = np.sin(2*th); return (w[:, None]*np.array(W)).sum(0)/w.sum()
def evol(W):
    n = len(W); out = []
    for i in range(n):
        m1, m2 = (W[i-1] + W[i])/2, (W[i] + W[(i+1)%n])/2; d1, d2 = W[i] - W[i-1], W[(i+1)%n] - W[i]
        out.append(meet(m1, np.array([-d1[1], d1[0]]), m2, np.array([-d2[1], d2[0]])))
    return out
mids = lambda W: [(W[i] + W[(i+1)%len(W)])/2 for i in range(len(W))]
H = lambda P: np.prod(np.sin(angles(P)/2))
tests = {
 'k107 (A\'/A) H': (lambda P, P1, P2: S(P1)/S(P)*H(P), (4, 8)),
 'k108 A\'/(A H)': (lambda P, P1, P2: S(P1)/(S(P)*H(P)), (6, 10)),
 'k120 sum cos alpha_1': (lambda P, P1, P2: sum(np.cos(np.arccos(np.clip((P[i]-f1)@(P[(i+1)%len(P)]-f1)/np.linalg.norm(P[i]-f1)/np.linalg.norm(P[(i+1)%len(P)]-f1), -1, 1))) for i in range(len(P))), (3, 4, 5, 6, 7)),
 'k501 A/A_K': (lambda P, P1, P2: S(P)/S(ped(P, K(P))), (3, 5, 7)),
 'k502 A\'/A\'_K\'': (lambda P, P1, P2: S(P1)/S(ped(P1, K(P1))), (3, 5, 7)),
 'k503 A\'\'/A\'\'_K\'\'': (lambda P, P1, P2: S(P2)/S(ped(P2, K(P2))), (3, 5, 7)),
 'k701 A/A_ev': (lambda P, P1, P2: S(P)/S(evol(P)), (5, 6, 7, 8)),
 'k702 A\'/A\'_ev': (lambda P, P1, P2: S(P1)/S(evol(P1)), (5, 6, 7, 8)),
 'k703 A\'\'/A\'\'_ev': (lambda P, P1, P2: S(P2)/S(evol(P2)), (5, 6, 7, 8)),
 'k803 sum cos theta^dag_1': (lambda P, P1, P2: np.sum(np.cos(angles([inv(X, f1) for X in P]))), (3, 5, 6, 7, 8)),
 'k807 A A^otimes': (lambda P, P1, P2: S(P)*S([(P2[i-1] + P2[i])/2 for i in range(len(P2))]), (4, 6, 8)),
 'k808 A/A^otimes': (lambda P, P1, P2: S(P)/S([(P2[i-1] + P2[i])/2 for i in range(len(P2))]), (3, 5, 7)),
 'k809 A\' A\'^ominus': (lambda P, P1, P2: S(P1)*S(mids(P)), (4, 6, 8)),
 'k810 A\'/A\'^ominus': (lambda P, P1, P2: S(P1)/S(mids(P)), (3, 5, 7)),
}
cache = {}
for name, (fn, Ns) in tests.items():
    line = []
    for N in Ns:
        if N not in cache: cache[N] = orbits(N)
        v = np.array([fn(*o) for o in cache[N]]); line.append(f"N={N}: mean {v.mean():.10g} spread {np.ptp(v):.1e}")
    print(f"{name:26s} " + " | ".join(line))
