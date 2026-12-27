# Numerical companion to prove.py: (i) the parallelogram is a genuine billiard orbit (sign of the reflection law),
# (ii) its sides are tangent to one fixed confocal ellipse, (iii) all invariants on several ellipses,
# (iv) the signs cos psi_1 = -cos psi_3, cos psi_2 = -cos psi_4, (v) denominators bounded away from 0.
import numpy as np
def run(a, b):
    c = np.sqrt(a*a - b*b); F = {1: np.array([-c, 0.]), 2: np.array([c, 0.])}
    area = lambda W: 0.5*sum(W[i,0]*W[(i+1)%len(W),1]-W[(i+1)%len(W),0]*W[i,1] for i in range(len(W)))
    inv = lambda X, Fc: Fc+(X-Fc)/np.sum((X-Fc)**2)
    def orbit(t):
        x1, y1 = a*np.cos(t), b*np.sin(t); r = np.sqrt(a**6*y1**2+b**6*x1**2)
        P1 = np.array([x1, y1]); P2 = np.array([-a**4*y1/r, b**4*x1/r]); return np.array([P1, P2, -P1, -P2])
    def tint(P, Q): return np.linalg.solve(np.array([[P[0]/a**2, P[1]/b**2], [Q[0]/a**2, Q[1]/b**2]]), [1, 1])
    def antipedal(W, Fc):
        return np.array([np.linalg.solve(np.array([W[i]-Fc, W[(i+1)%4]-Fc]), [W[i]@(W[i]-Fc), W[(i+1)%4]@(W[(i+1)%4]-Fc)]) for i in range(4)])
    def cosang(W, i):
        U = W[i-1]-W[i]; V = W[(i+1)%4]-W[i]; return U@V/np.linalg.norm(U)/np.linalg.norm(V)
    worst = {}; lam = []
    for t in np.linspace(0.01, 2*np.pi, 400):
        P = orbit(t)
        for i in range(4):   # reflection law with signs: unit vectors to neighbours symmetric about the normal
            Q = P[i]; n = np.array([Q[0]/a**2, Q[1]/b**2]); n /= np.linalg.norm(n); tg = np.array([-n[1], n[0]])
            U = (P[i-1]-Q)/np.linalg.norm(P[i-1]-Q); V = (P[(i+1)%4]-Q)/np.linalg.norm(P[(i+1)%4]-Q)
            worst['law'] = max(worst.get('law', 0), abs(U@tg + V@tg), abs(U@n - V@n))
        # confocal caustic x^2/(a^2-l) + y^2/(b^2-l) = 1 tangent to side P1P2: solve for l
        d = P[1]-P[0]; nrm = np.array([-d[1], d[0]]); nrm /= np.linalg.norm(nrm); p = nrm@P[0]
        lam.append((a*a*nrm[0]**2 + b*b*nrm[1]**2 - p*p))   # support function: p^2 = (a^2-l)n_x^2 + (b^2-l)n_y^2
        A = area(P); Pp = np.array([tint(P[i], P[(i+1)%4]) for i in range(4)])
        for j in (1, 2):
            Ad = area(np.array([inv(X, F[j]) for X in P])); Apd = area(np.array([inv(X, F[j]) for X in Pp]))
            ant = antipedal(Pp, F[j]); S = area(ant)
            C2 = sum((ant[i][0]*ant[(i+1)%4][1]-ant[i][1]*ant[(i+1)%4][0])*(ant[i]+ant[(i+1)%4]) for i in range(4))/(6*S)
            worst['k804b'] = max(worst.get('k804b', 0), abs(A*Ad-4))
            worst['k806b'] = max(worst.get('k806b', 0), abs(Apd/Ad-0.5))
            worst['k406b_C0'] = max(worst.get('k406b_C0', 0), np.abs(ant.mean(0)).max())
            worst['k406b_C2'] = max(worst.get('k406b_C2', 0), np.abs(C2-F[j]/3).max())
            worst['min|X-F|'] = min(worst.get('min|X-F|', 9), min(np.linalg.norm(X-F[j]) for X in np.vstack([P, Pp])))
            worst['min|S|'] = min(worst.get('min|S|', 9), abs(S))
        Q = antipedal(np.array([inv(X, F[1]) for X in P]), F[1]); cs = [cosang(Q, i) for i in range(4)]
        M = np.array([[q@q, q[0], q[1], 1] for q in Q]); worst['k812b_concyclic_det/scale'] = max(worst.get('k812b_concyclic_det/scale', 0), abs(np.linalg.det(M))/np.abs(M).max()**2)
        worst['k812b_sum'] = max(worst.get('k812b_sum', 0), abs(sum(cs)))
        worst['k812b_max(cos1*cos3,cos2*cos4)'] = max(worst.get('k812b_max(cos1*cos3,cos2*cos4)', -9), cs[0]*cs[2], cs[1]*cs[3])
    print(f"a={a}, b={b}: caustic parameter spread {np.ptp(lam):.2e}; " + ", ".join(f"{k}={v:.2e}" for k, v in worst.items()))
for a, b in [(1.7, 1.0), (1.1, 1.0), (3.0, 1.0), (10.0, 1.0), (1.01, 1.0)]:
    run(a, b)
