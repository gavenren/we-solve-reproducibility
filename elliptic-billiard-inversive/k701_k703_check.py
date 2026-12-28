# k701-k703: evolute polygons. Checks
#  (1) circumcentre of three points (al cos t_j, be sin t_j) of an ellipse equals
#      ((al^2-be^2)/(4 al)) (sum cos t_j + cos(t1+t2+t3)),  -((al^2-be^2)/(4 be)) (sum sin t_j - sin(t1+t2+t3));
#  (2) P, P'' and P' lie on ellipses (a,b), (a_c,b_c), (a^2/a_c, b^2/b_c) with e^{it} = sn + i cn at u_i (resp. u_i + delta/2);
#  (3) A_ev/A, A'_ev/A', A''_ev/A'' constant for N = 5..12;
#  (4) (mpmath) sn(iK'+x) + i cn(iK'+x) = (1 + dn x)/(k sn x), which makes the double-pole coefficients cancel.
exec(open("k107_k108_check.py").read().split("\nfor (a, b) in [(1.5")[0])
from scipy.special import ellipkinc, ellipj, ellipk
import mpmath as mp
def circ(A, B, Cc):
    ax, ay = A; bx, by = B; cx, cy = Cc
    d = 2*(ax*(by-cy)+bx*(cy-ay)+cx*(ay-by))
    ux = ((ax*ax+ay*ay)*(by-cy)+(bx*bx+by*by)*(cy-ay)+(cx*cx+cy*cy)*(ay-by))/d
    uy = ((ax*ax+ay*ay)*(cx-bx)+(bx*bx+by*by)*(ax-cx)+(cx*cx+cy*cy)*(bx-ax))/d
    return np.array([ux, uy])
def evol(W): n = len(W); return [circ(W[i-1], W[i], W[(i+1) % n]) for i in range(n)]
rng = np.random.default_rng(1); ferr = 0
for _ in range(200):
    al, be = 1+rng.random()*2, 0.3+rng.random(); t = rng.random(3)*2*np.pi
    pts = [np.array([al*np.cos(x), be*np.sin(x)]) for x in t]; s = t.sum()
    f = np.array([(al*al-be*be)/(4*al)*(np.cos(t).sum()+np.cos(s)), -(al*al-be*be)/(4*be)*(np.sin(t).sum()-np.sin(s))])
    ferr = max(ferr, np.linalg.norm(circ(*pts)-f)/np.linalg.norm(f))
print("circumcentre formula, 200 random triples: max rel err %.1e" % ferr)
for (a, b) in [(1.5, 1.0), (2.3, 1.0)]:
  c0 = np.sqrt(a*a-b*b)
  for N in (5, 6, 7, 8, 9, 10, 12):
    acm, bcm = C.caustic(mpf(a), mpf(b), N, 1); ac, bc = float(acm), float(bcm); m = c0**2/ac**2
    rows = []; perr = 0
    for kk in range(6):
        Ps,_,_ = C.orbit(mpf(a), mpf(b), acm, bcm, mpf(kk)*mpf('0.517')+mpf('0.05'), N); P = [np.array([float(u[0]),float(u[1])]) for u in Ps]
        phi = np.unwrap([np.arctan2(p[0]/a, p[1]/b) for p in P]); uu = ellipkinc(phi, m); d = uu[1]-uu[0]
        Pc = contact(P, ac, bc); Pp = tangents_outer(P, a, b)
        for i in range(N):
            s, c, _, _ = ellipj(uu[0]+i*d+d/2, m); perr = max(perr, np.linalg.norm(Pp[i]-np.array([a*a/ac*s, b*b/bc*c])))
        rows.append((area(evol(P))/area(P), area(evol(Pp))/area(Pp), area(evol(Pc))/area(Pc)))
    o = np.array(rows); rel = lambda j: np.ptp(o[:,j])/abs(o[:,j].mean())
    print(a, N, "P' on (a^2/a_c, b^2/b_c) err %.1e | A_ev/A %.0e | A'_ev/A' %.0e | A''_ev/A'' %.0e" % (perr, rel(0), rel(1), rel(2)))
mp.mp.dps = 30; m = 0.6; Kp = mp.ellipk(1-m); x = mp.mpf('0.37')
lhs = mp.ellipfun('sn', 1j*Kp+x, m=m) + 1j*mp.ellipfun('cn', 1j*Kp+x, m=m); rhs = (1+mp.ellipfun('dn', x, m=m))/(mp.sqrt(m)*mp.ellipfun('sn', x, m=m))
print("sn+i cn at iK'+x vs (1+dn x)/(k sn x): %.1e" % abs(lhs-rhs))
