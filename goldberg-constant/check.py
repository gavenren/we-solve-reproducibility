"""Numerical check of formula (1) in Ji-Wang-Yu, arXiv:2612.36718, Theorem 1.1:
   A_2 = mu = tan(pi/4 * (1 - U(sqrt 2))),
where U is the harmonic measure on Q = {0<x<2, x^2+y^2>x} with U=0 on the imaginary axis and U=1 on the
circle |z-1/2|=1/2 and the line x=2. The paper states A_2 ~ 0.02529002677.
Method: 5-point finite differences with Shortley-Weller stencils at the circle, symmetry y -> -y
(Neumann on the real segment 1<x<2), truncation at y=Y with U=x/2 (error ~ e^{-pi Y}), Richardson
extrapolation in the mesh size. Independent of the paper's own computation."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spl, math
def solve(n, Y=5.0):
    h = 1.0 / n; nx = 2 * n; ny = int(round(Y * n))
    inside = lambda x, y: 0 < x < 2 and x * x + y * y > x
    idx = {}
    for j in range(0, ny):
        for i in range(1, nx):
            x, y = i * h, j * h
            if inside(x, y) or (j == 0 and x > 1): idx[(i, j)] = len(idx)
    N = len(idx); rows = []; cols = []; vals = []; b = np.zeros(N)
    def circ_dist(x, y, dx, dy):          # distance along (dx,dy) to the circle |z-1/2|=1/2, in units of h
        # solve |(x-1/2)+t dx, y+t dy|=1/2 for smallest t>0
        px, py = x - 0.5, y; A = dx*dx+dy*dy; B = 2*(px*dx+py*dy); C = px*px+py*py-0.25
        disc = B*B-4*A*C
        if disc < -1e-12: return None
        disc = max(disc, 0.0)
        ts = [t for t in ((-B-math.sqrt(disc))/(2*A), (-B+math.sqrt(disc))/(2*A)) if t > 1e-14]
        return min(ts)/h if ts else None
    for (i, j), k in idx.items():
        x, y = i * h, j * h
        diag = 0.0
        # x-direction
        for axis in (0, 1):
            nb = []
            for s in (1, -1):
                ii, jj = (i + s, j) if axis == 0 else (i, j + s)
                xx, yy = ii * h, jj * h
                if axis == 1 and jj < 0: ii, jj = i, 1; xx, yy = x, h      # reflection y -> -y
                if axis == 1 and jj == ny: nb.append((1.0, None, x / 2)); continue
                if ii == 0: nb.append((1.0, None, 0.0)); continue
                if ii == nx: nb.append((1.0, None, 1.0)); continue
                if (ii, jj) in idx: nb.append((1.0, idx[(ii, jj)], None)); continue
                t = circ_dist(x, y, s if axis == 0 else 0, (s if axis == 1 else 0))
                if t is None: raise RuntimeError((i, j, ii, jj, axis, s))
                nb.append((min(t, 1.0), None, 1.0))
            (a1, k1, v1), (a2, k2, v2) = nb      # Shortley-Weller: distances a1 (plus side), a2 (minus side)
            c1 = 2.0 / (a1 * (a1 + a2)); c2 = 2.0 / (a2 * (a1 + a2)); diag += c1 + c2
            for c, kk, v in ((c1, k1, v1), (c2, k2, v2)):
                if kk is None: b[k] += c * v
                else: rows.append(k); cols.append(kk); vals.append(-c)
        rows.append(k); cols.append(k); vals.append(diag)
    M = sp.csr_matrix((vals, (rows, cols)), shape=(N, N))
    u = spl.spsolve(M.tocsc(), b)
    i0 = int(round(math.sqrt(2) * n)); x0 = i0 * h
    # interpolate along the real axis to sqrt(2) (quadratic)
    xs = np.array([(i0 + d) * h for d in (-1, 0, 1)]); us = np.array([u[idx[(i0 + d, 0)]] for d in (-1, 0, 1)])
    return float(np.polyval(np.polyfit(xs, us, 2), math.sqrt(2)))
if __name__ == '__main__':
    res = {}
    for n in (50, 100, 200, 400):
        res[n] = solve(n); mu = math.tan(math.pi / 4 * (1 - res[n]))
        print(f'h=1/{n}: U(sqrt2) = {res[n]:.9f}, mu = {mu:.9f}', flush=True)
    ext = (4 * res[400] - res[200]) / 3
    print(f'Richardson (h^2): U(sqrt2) = {ext:.9f}, mu = {math.tan(math.pi/4*(1-ext)):.9f}  (paper: A_2 ~ 0.02529002677)')
