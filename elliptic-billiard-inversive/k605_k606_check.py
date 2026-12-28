# k605a/k606: the focal pedal areas of P and of the outer polygon P are constant multiples of S (polar area at f1) or of
# S* (polar area of the centrally reflected orbit): checks the ratios are constant, the k606 identity, and k605a (odd N).
exec(open('k601_k602_k903_check.py').read().split("for (a, b) in")[0])
def tangents_outer(P, a, b):
    n = len(P); out = []
    for i in range(n):
        U, V = P[i], P[(i+1)%n]
        dU = np.array([-a*a*U[1], b*b*U[0]]); dV = np.array([-a*a*V[1], b*b*V[0]])
        out.append(meet(U, dU, V, dV))
    return out
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b); f1 = np.array([-c0, 0.]); f2 = -f1
  for N in (3,4,5,6,7,8):
    ac, bc = C.caustic(mpf(a), mpf(b), N, 1); rows = []
    for kk in range(4):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), ac, bc, mpf(kk)*mpf('0.917')+mpf('0.05'), N); P=[np.array([float(p[0]),float(p[1])]) for p in Ps]
        Pp = tangents_outer(P, a, b)
        Ab1, Ab2 = area(pedal(P, f1)), area(pedal(P, f2)); Ap1, Ap2 = area(pedal(Pp, f1)), area(pedal(Pp, f2))
        t, pol, I, r = tl(P, f1); S = area(pol); tS, polS, _, _ = tl([-X for X in P], f1); Sst = area(polS)
        rows.append((Ab2/S, Ab1/Sst, Ap2/S, Ap1/Sst, Ab1*Ap2 - Ab2*Ap1, Ap1*Ap2, S*Sst))
    o = np.array(rows)
    print(a, N, "Abar2/S ±%.1e Abar1/S* ±%.1e Abar'2/S ±%.1e Abar'1/S* ±%.1e | k606 resid %.1e | k605a %.10f ±%.1e | SS* ±%.1e" % (
        np.ptp(o[:,0]), np.ptp(o[:,1]), np.ptp(o[:,2]), np.ptp(o[:,3]), np.abs(o[:,4]).max(), o[:,5].mean(), np.ptp(o[:,5]), np.ptp(o[:,6])))
