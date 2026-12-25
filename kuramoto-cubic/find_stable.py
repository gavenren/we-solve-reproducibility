"""Search for stable non-synchronized equilibria of the homogeneous Kuramoto model
d theta_i/dt = sum_{j~i} sin(theta_j - theta_i) on uniform random 3-regular graphs.

For each graph: run the gradient flow from uniform random phases, polish with Newton's
method on the complement of the all-ones vector, and certify (in floating point) a nearby
true equilibrium with the Newton-Kantorovich test
    h = ||H^+||^2 * Lip * ||grad|| <= 1/2,
where H is the Hessian (cos-weighted Laplacian) restricted to 1-perp, ||H^+|| = 1/lambda_2,
and Lip = 12 bounds the Lipschitz constant of the Hessian in operator norm for max degree 3
(||sum_e (cos d_e - cos d'_e) L_e|| <= max_v sum_{e at v} 2|d_e - d'_e| <= 3*2*2*||theta-theta'||).
A certified non-constant equilibrium whose Hessian is positive definite on 1-perp
(lambda_2 > 0, with margin far above the Kantorovich radius times Lip) is a strict local
minimum of the energy modulo rotation, so a positive-measure set of initial phases does not
synchronize. The output also reports whether max|Delta_e| < pi/2 (the sufficient condition of
Carvallo-Groisman-Mitsche, Prop. 1.3).
Usage: python3 find_stable.py n graphs tries seed
"""
import sys, numpy as np, networkx as nx, scipy.sparse as sp, scipy.sparse.linalg as sla

def setup(G):
    E = np.array(G.edges()); n = G.number_of_nodes()
    return E, n

def grad(th, E, n):  # gradient of energy sum_e (1-cos(th_v-th_u))
    d = th[E[:,1]] - th[E[:,0]]; s = np.sin(d)
    g = np.zeros(n); np.add.at(g, E[:,0], -s); np.add.at(g, E[:,1], s)
    return g

def hess(th, E, n):
    d = th[E[:,1]] - th[E[:,0]]; w = np.cos(d)
    A = sp.coo_matrix((np.r_[w,w], (np.r_[E[:,0],E[:,1]], np.r_[E[:,1],E[:,0]])), shape=(n,n)).tocsr()
    return (sp.diags(np.asarray(A.sum(1)).ravel()) - A).tocsc()

def run(G, rng, steps=20000, dt=0.2):
    E, n = setup(G)
    th = rng.uniform(0, 2*np.pi, n)
    for _ in range(steps):
        th -= dt*grad(th, E, n)
    # Newton polish on 1-perp (pin vertex 0)
    for _ in range(30):
        g = grad(th, E, n)
        if np.linalg.norm(g) < 1e-13: break
        H = hess(th, E, n)[1:,1:]
        th[1:] -= sla.spsolve(H, g[1:])
    g = grad(th, E, n)
    d = np.angle(np.exp(1j*(th[E[:,1]] - th[E[:,0]])))
    order = abs(np.exp(1j*th).mean())
    H = hess(th, E, n).toarray()
    ev = np.linalg.eigvalsh(H)
    lam2 = ev[1]; lam1 = ev[0]
    h = (1/lam2)**2 * 12 * np.linalg.norm(g) if lam2 > 0 else np.inf
    return dict(res=np.linalg.norm(g), maxd=np.abs(d).max(), lam1=lam1, lam2=lam2, order=order, h=h,
                sync=np.abs(d).max() < 1e-6)

if __name__ == "__main__":
    n, ng, tries, seed = map(int, sys.argv[1:5])
    rng = np.random.default_rng(seed)
    for gi in range(ng):
        G = nx.random_regular_graph(3, n, seed=int(rng.integers(1<<31)))
        assert nx.is_connected(G)
        found = None
        for t in range(tries):
            r = run(G, rng)
            if not r['sync'] and r['lam2'] > 1e-8 and r['h'] <= 0.5:
                found = (t, r); break
        if found:
            t, r = found
            print(f"graph {gi}: certified stable non-sync equilibrium on try {t+1}: |grad|={r['res']:.1e} "
                  f"max|Delta|={r['maxd']:.4f} (below pi/2: {r['maxd']<np.pi/2}) lambda2={r['lam2']:.2e} Kantorovich h={r['h']:.1e} order param={r['order']:.3f}", flush=True)
        else:
            print(f"graph {gi}: none found in {tries} tries", flush=True)
