"""Numerical check of Reznik-Garcia-Koiller invariants k117 and k118 (Stachel's theorems).
Billiard in E: x^2/a^2+y^2/b^2=1 with confocal elliptic caustic C (semi-axes ac, bc).
The orbit is tracked by the parameter s of the contact point C(s)=(ac cos s, bc sin s)."""
from mpmath import mp, mpf, cos, sin, atan2, sqrt, acos, pi, findroot
mp.dps = 40

def step(a, b, ac, bc, s):
    # tangent line to C at s: x cos s/ac + y sin s/bc = 1 ; intersect with E, move forward
    c0, s0 = cos(s), sin(s)
    T = (-ac*s0, bc*c0)                      # direction of increasing s
    Q = (ac*c0, bc*s0)                       # contact point
    # point Q + t T on E: quadratic in t
    A = T[0]**2/a**2 + T[1]**2/b**2
    B = 2*(Q[0]*T[0]/a**2 + Q[1]*T[1]/b**2)
    Cc = Q[0]**2/a**2 + Q[1]**2/b**2 - 1
    t = (-B + sqrt(B*B - 4*A*Cc))/(2*A)      # forward intersection
    P = (Q[0] + t*T[0], Q[1] + t*T[1])
    # other tangent from P: x cos u/ac + y sin u/bc = 1 -> R cos(u-phi)=1
    X, Y = P[0]/ac, P[1]/bc
    R = sqrt(X*X + Y*Y); phi = atan2(Y, X); d = acos(1/R)
    u = phi + d                               # the tangent ahead (s < u)
    while u <= s: u += 2*pi
    while u - s > 2*pi: u -= 2*pi
    return P, Q, t, u

def orbit(a, b, ac, bc, s, N):
    Ps, Qs, out = [], [], s
    for _ in range(N):
        P, Q, t, out = step(a, b, ac, bc, out); Ps.append(P); Qs.append(Q)
    return Ps, Qs, out - s

def caustic(a, b, N, tau):
    c2 = a*a - b*b
    f = lambda bc: orbit(a, b, sqrt(bc*bc + c2), bc, mpf('0.3'), N)[2] - 2*pi*tau
    lo, hi = mpf('1e-6'), b*(1 - mpf('1e-9'))
    for _ in range(200):
        mid = (lo + hi)/2
        if f(mid) > 0: lo = mid
        else: hi = mid
    return sqrt(lo*lo + c2), lo

def dist(p, q): return sqrt((p[0]-q[0])**2 + (p[1]-q[1])**2)

a, b = mpf('1.5'), mpf(1)
print('ellipse a=1.5, b=1; N, turning number, caustic (ac, bc), closure error;')
print('then over 6 starting points: spread of sum l, sum r, L/2 (k118) or prod l, prod r (k117)')
for N, tau in [(3,1),(5,1),(5,2),(7,1),(7,3),(9,2),(4,1),(6,1),(8,1),(8,3),(10,1),(10,3),(12,5)]:
    ac, bc = caustic(a, b, N, tau)
    vals = []
    for k in range(6):
        s = mpf(k)*mpf('0.917') + mpf('0.05')
        Ps, Qs, adv = orbit(a, b, ac, bc, s, N)
        # P_i = Ps[i-1]; side P_i P_{i+1} touches C at the contact following P_i
        # contact for side from Ps[i] to Ps[i+1] is the tangent point used to leave Ps[i]
        u = s; Q_list = []
        for _ in range(N + 1):
            P, Q, t, u = step(a, b, ac, bc, u); Q_list.append(Q)
        # step returns P_{j} reached along tangent at Q_{j}; so side (P_j -> P_{j+1}) touches Q_list[j+1]
        P_list = Ps
        l = [dist(Q_list[j+1], P_list[j]) for j in range(N)]
        r = [dist(P_list[(j+1) % N], Q_list[j+1]) for j in range(N)]
        L = sum(dist(P_list[j], P_list[(j+1) % N]) for j in range(N))
        clo = abs(adv - 2*pi*tau)
        pl = mpf(1); pr = mpf(1)
        for x in l: pl *= x
        for x in r: pr *= x
        vals.append((sum(l), sum(r), L/2, pl, pr, clo))
    sp = lambda k: max(v[k] for v in vals) - min(v[k] for v in vals)
    cl = max(v[5] for v in vals)
    if N % 2:
        dev = max(abs(v[0]-v[2]) + abs(v[1]-v[2]) for v in vals)
        print(f'N={N:2d} tau={tau} bc={float(bc):.6f} closure={float(cl):.1e}  k118: |sum l - L/2|+|sum r - L/2| max={float(dev):.1e}; spread(prod l)={float(sp(3)):.3e}')
    else:
        print(f'N={N:2d} tau={tau} bc={float(bc):.6f} closure={float(cl):.1e}  k117: spread(prod l)={float(sp(3)):.1e} spread(prod r)={float(sp(4)):.1e} prod l={float(vals[0][3]):.10f}; spread(sum l)={float(sp(0)):.3e}')
