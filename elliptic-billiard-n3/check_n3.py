# Numerical check of the N=3 setup used in prove_908b.py and of invariant k908,b (equal pedal areas).
import numpy as np
a, b = 1.7, 1.0; c = np.sqrt(a*a-b*b); d = np.sqrt(a**4 - a*a*b*b + b**4)
ac, bc = a*(d-b*b)/(a*a-b*b), b*(a*a-d)/(a*a-b*b); A, B = ac**2, bc**2
print("confocal:", A - B, c*c)
def second(P, m):   # second intersection of y - y1 = m (x - x1) with E
    x1, y1 = P; k = y1 - m*x1
    # x^2/a^2 + (m x + k)^2/b^2 = 1 -> (1/a^2 + m^2/b^2) x^2 + 2 m k/b^2 x + k^2/b^2 - 1 = 0 ; x1 + x2 = -2mk/b^2 / (...)
    x2 = -2*m*k/b**2/(1/a**2 + m*m/b**2) - x1; return np.array([x2, m*x2 + k])
def tri(t):
    P1 = np.array([a*np.cos(t), b*np.sin(t)]); x1, y1 = P1
    D = A*y1**2 + B*x1**2 - A*B; s = np.sqrt(D)
    mp, mm = (x1*y1 + s)/(x1*x1 - A), (x1*y1 - s)/(x1*x1 - A)
    return P1, second(P1, mp), second(P1, mm)
inv = lambda X, F: F + (X-F)/np.sum((X-F)**2)
def foot(F, U, V): dd = V-U; return U + ((F-U)@dd)/(dd@dd)*dd
area = lambda W: 0.5*sum(W[i][0]*W[(i+1)%3][1]-W[(i+1)%3][0]*W[i][1] for i in range(3))
for t in (0.3, 0.9, 1.4, 2.2):
    P = tri(t)
    # check P2P3 tangent to caustic: line through P2,P3, support function
    u = P[2]-P[1]; n = np.array([-u[1], u[0]]); n /= np.linalg.norm(n); p = n@P[1]
    tang = p*p - (A*n[0]**2 + B*n[1]**2)
    peds = []
    for F in (np.array([-c, 0.]), np.array([c, 0.])):
        Q = [inv(X, F) for X in P]; peds.append(area([foot(F, Q[i], Q[(i+1)%3]) for i in range(3)]))
    print(f"t={t}: side P2P3 tangency residual {tang:.1e}; pedal areas {peds[0]:.12f} {peds[1]:.12f}")
# check the circumcentre formula for the pedal vertices used in prove_908b_flint2.py
def circ(u, v):
    uu, vv = u@u, v@v; den = 2*(u[0]*v[1]-u[1]*v[0]); return np.array([uu*v[1]-vv*u[1], vv*u[0]-uu*v[0]])/den
P = tri(0.7); F = np.array([-c, 0.]); Q = [inv(X, F) for X in P]
for i in range(3):
    o = circ(P[i]-F, P[(i+1)%3]-F); print("circumcentre formula error:", np.linalg.norm(F + o/(2*(o@o)) - foot(F, Q[i], Q[(i+1)%3])))
# check the closed form A_ped = A_Q * (k1 k2 + k2 k3 + k3 k1), k_i = cr_i / L_i^2, cr_i = (P_i-F) x (P_{i+1}-F), L_i = |P_i P_{i+1}|
cross = lambda u, v: u[0]*v[1] - u[1]*v[0]
for t in (0.3, 1.1, 2.5):
    P = tri(t)
    for F in (np.array([-c, 0.]), np.array([c, 0.])):
        Q = [inv(X, F) for X in P]
        direct = area([foot(F, Q[i], Q[(i+1)%3]) for i in range(3)])
        k = [cross(P[i]-F, P[(i+1)%3]-F)/np.sum((P[i]-P[(i+1)%3])**2) for i in range(3)]
        print(f"closed form check t={t}: direct {direct:.15f}  formula {area(Q)*(k[0]*k[1]+k[1]*k[2]+k[2]*k[0]):.15f}")
# Lemma 3: cr_{1,i} cr_{2,i} = B L_i^2 (product of focal distances to a caustic tangent = B), hence
#   A_ped(f_j) = 2 A B^2 A_j^dagger / prod_i cr_{j',i}   (j' = other focus), and k908,b <=> A_1^dag prod cr_1 = A_2^dag prod cr_2
for t in (0.4, 1.3):
    P = tri(t); f1, f2 = np.array([-c, 0.]), np.array([c, 0.])
    cr = lambda F: [cross(P[i]-F, P[(i+1)%3]-F) for i in range(3)]
    L2 = [np.sum((P[i]-P[(i+1)%3])**2) for i in range(3)]
    print("lemma3 residuals:", [cr(f1)[i]*cr(f2)[i] - B*L2[i] for i in range(3)])
    Ar = area(P); AQ = [area([inv(X, F) for X in P]) for F in (f1, f2)]
    for F, Aq, G in ((f1, AQ[0], f2), (f2, AQ[1], f1)):
        Q = [inv(X, F) for X in P]
        print("  pedal direct vs Lemma-3 formula:", area([foot(F, Q[i], Q[(i+1)%3]) for i in range(3)]), 2*Ar*B*B*Aq/np.prod(cr(G)))
    print("  A1dag*prod cr1, A2dag*prod cr2:", AQ[0]*np.prod(cr(f1)), AQ[1]*np.prod(cr(f2)))
