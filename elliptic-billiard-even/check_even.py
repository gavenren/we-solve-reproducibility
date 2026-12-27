# Numerical sanity check of the central-symmetry argument for even N (N = 4, 6, 8, 10):
# P_{i+N/2} = -P_i, and the ratios k905, k906, k908,a equal 1; centroids in k406,a equal O.
import numpy as np
from scipy.optimize import brentq
a, b = 1.6, 1.0; c = np.sqrt(a*a-b*b); F = [np.array([-c, 0.]), np.array([c, 0.])]
def next_vertex(P, lam, prev_dir=None):
    # tangent lines from P to caustic x^2/(a^2-lam)+y^2/(b^2-lam)=1; choose the ccw one; intersect with E
    A2, B2 = a*a-lam, b*b-lam
    # direction d = (cos t, sin t): line P + s d tangent iff (P.n)^2 = A2 n_x^2 + B2 n_y^2 with n = (-sin t, cos t)
    f = lambda t: (-P[0]*np.sin(t)+P[1]*np.cos(t))**2 - (A2*np.sin(t)**2 + B2*np.cos(t)**2)
    ts = np.linspace(0, 2*np.pi, 721); v = f(ts); roots = []
    for i in range(720):
        if v[i]*v[i+1] < 0: roots.append(brentq(f, ts[i], ts[i+1]))
    best = None
    for t in roots:
        d = np.array([np.cos(t), np.sin(t)])
        # second intersection with E: s = -2 (P.d/a^2 stuff)
        qa = d[0]**2/a**2 + d[1]**2/b**2; qb = 2*(P[0]*d[0]/a**2 + P[1]*d[1]/b**2); s = -qb/qa
        if s > 1e-9:
            Q = P + s*d
            if np.cross(np.r_[P, 0], np.r_[Q, 0])[2] > 0: best = Q      # counter-clockwise
    return best
def orbit(lam, P0, N):
    Ps = [P0]
    for _ in range(N): Ps.append(next_vertex(Ps[-1], lam))
    return np.array(Ps)
def closure(lam, N):
    P0 = np.array([a*np.cos(0.3), b*np.sin(0.3)]); Ps = orbit(lam, P0, N)
    return np.arctan2(Ps[-1][1]/b, Ps[-1][0]/a) - 0.3
area = lambda W: 0.5*sum(W[i,0]*W[(i+1)%len(W),1]-W[(i+1)%len(W),0]*W[i,1] for i in range(len(W)))
inv = lambda X, Fc: Fc+(X-Fc)/np.sum((X-Fc)**2)
def tint(P, Q): return np.linalg.solve(np.array([[P[0]/a**2, P[1]/b**2], [Q[0]/a**2, Q[1]/b**2]]), [1, 1])
def foot(Fc, A, B):
    d = B-A; return A + ((Fc-A)@d)/(d@d)*d
def antipedal(W, Fc):
    n = len(W); return np.array([np.linalg.solve(np.array([W[i]-Fc, W[(i+1)%n]-Fc]), [W[i]@(W[i]-Fc), W[(i+1)%n]@(W[(i+1)%n]-Fc)]) for i in range(n)])
for N in (4, 6, 8, 10):
    lams = np.linspace(1e-4, b*b-1e-4, 400); vals = []
    for l in lams:
        try: vals.append(np.angle(np.exp(1j*closure(l, N))))
        except Exception: vals.append(np.nan)
    vals = np.array(vals); lam = None
    for i in range(len(lams)-1):
        if np.isfinite(vals[i]) and np.isfinite(vals[i+1]) and vals[i]*vals[i+1] < 0 and abs(vals[i]-vals[i+1]) < 1:
            lam = brentq(lambda l: np.angle(np.exp(1j*closure(l, N))), lams[i], lams[i+1]); break
    worst = 0; rat = []
    for t0 in np.linspace(0.05, 3.0, 12):
        P = orbit(lam, np.array([a*np.cos(t0), b*np.sin(t0)]), N)[:N]
        worst = max(worst, np.abs(P[N//2:] + P[:N//2]).max())
        Pp = np.array([tint(P[i], P[(i+1)%N]) for i in range(N)])
        # caustic contact points P''
        A2, B2 = a*a-lam, b*b-lam
        Ppp = []
        for i in range(N):
            d = P[(i+1)%N]-P[i]; n = np.array([-d[1], d[0]]); n /= np.linalg.norm(n)
            if n@P[i] < 0: n = -n
            p = n@P[i]; Ppp.append(np.array([A2*n[0], B2*n[1]])/p)          # contact point of tangent line n.X = p
        Ppp = np.array(Ppp)
        # foci of the elliptic locus of P': fit its semi-axes from many orbits is costly; use symmetry only (f'_2 = -f'_1),
        # with f'_1 = (-1, 0) as a stand-in point on the axis: the symmetry argument needs only f'_2 = -f'_1.
        fp = [np.array([-0.7, 0.]), np.array([0.7, 0.])]
        r905 = area(np.array([inv(X, F[0]) for X in Ppp]))/area(np.array([inv(X, F[1]) for X in Ppp]))
        r906 = area(np.array([inv(X, fp[0]) for X in Pp]))/area(np.array([inv(X, fp[1]) for X in Pp]))
        ped = lambda j: area(np.array([foot(F[j], *(lambda W: (W[i], W[(i+1)%N]))(np.array([inv(X, F[j]) for X in P]))) for i in range(N)]))
        r908 = ped(0)/ped(1)
        ant = antipedal(Pp, np.zeros(2)); S = area(ant)
        C2 = sum((ant[i][0]*ant[(i+1)%N][1]-ant[i][1]*ant[(i+1)%N][0])*(ant[i]+ant[(i+1)%N]) for i in range(N))/(6*S)
        rat.append([r905, r906, r908, *ant.mean(0), *C2])
    rat = np.array(rat)
    print(f"N={N}: caustic lambda={lam:.6f}; max|P_(i+N/2)+P_i|={worst:.1e}; k905 ratio in [{rat[:,0].min():.12f},{rat[:,0].max():.12f}], "
          f"k906 [{rat[:,1].min():.12f},{rat[:,1].max():.12f}], k908a [{rat[:,2].min():.12f},{rat[:,2].max():.12f}], k406a max|C0|,|C2| = {np.abs(rat[:,3:]).max():.1e}")
