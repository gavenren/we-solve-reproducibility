# Stable non-synchronized states on random cubic graphs (Kuramoto)

`find_stable.py n graphs tries seed` samples uniform random 3-regular graphs (networkx),
runs the homogeneous Kuramoto gradient flow from uniform random phases, polishes the end
state with Newton's method, and reports a non-constant equilibrium whose Hessian
(cos-weighted Laplacian) is positive definite on the complement of the all-ones vector.
A Newton-Kantorovich test (floating point) confirms a true equilibrium nearby. Such an
equilibrium is a strict local minimum of the energy, so the graph is not globally synchronizing.

`out.txt`: runs with n = 100, 500, 2000, 20 graphs each, at most 10 random starts per graph
(seeds 100, 500, 2000). Stable non-synchronized equilibria found in 14/20, 13/20, 17/20 graphs.
"none found" means only that 10 random starts all synchronized (or did not converge).
Eigenvalues are computed in double precision (numpy eigvalsh); this is numerical evidence,
not an interval-arithmetic proof.
