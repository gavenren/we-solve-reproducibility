# Erdős #1131: numerics for Yi–Gill–Bu (arXiv:2612.04889)

I(x) = ∫_{-1}^{1} Σ_k ℓ_k(t)² dt, where ℓ_k are the Lagrange fundamental polynomials for nodes x in [−1,1].
Erdős–Szabados–Varma–Vértesi asked whether min I = 2 − (1+o(1))/n. Yi–Gill–Bu claim
min I = 2 − (c*+o(1))/n with c* = Γ(1/4)⁴/(16π²) = 1.094220…, attained asymptotically by the
Gauss–Lobatto nodes of the weight (1−x²)^{1/4}. They also claim I > 2 − 5/n for all n ≥ 3.

`check.py` (`out.txt`) does two things:
- It evaluates I exactly: barycentric evaluation of the ℓ_k, then a Gauss–Legendre rule that is
  exact for degree 2n−2. The nodes are ±1 together with the zeros of P^{(5/4,5/4)}_{n−2}, for n up
  to 800. n(2−I) decreases monotonically, from 1.2000 (n=3) through 1.0954 (n=64) to 1.09430 (n=800),
  towards c* = 1.09422. That is well above 1.
- It minimises I over all node sets (L-BFGS-B, from two starting configurations) for n ≤ 48.
  The optimum is only slightly better: n(2 − min I) = 1.1570 (n=4), …, 1.0960 (n=48). In every case
  min I > 2 − 5/n, and min I lies below the classical upper bound 2 − 2/(2n−1).

So the numerics agree with the claimed negative answer and the claimed constant. They do not prove
it: local optimisation cannot certify a global minimum. The paper's proof was not checked.
