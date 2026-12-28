# Elliptic-billiard invariant k606 for N = 3: exact proof

Claim (N = 3): Abar_1 / Abar_2 = Abar'_1 / Abar'_2, where Abar_j (Abar'_j) is the signed area of the pedal
polygon of the 3-periodic orbit P (of the outer triangle P') with respect to the focus f_j.

- `prove_k606_n3_X.py`: the proof. Denominator-free form: for the feet H_i of F on lines through Q_i with
  direction d_i, 2 Abar prod_k |d_k|^2 = sum_i kappa_i kappa_{i+1} (d_i x d_{i+1}) |d_{i+2}|^2 with
  kappa_i = (Q_i - F) . rot(d_i); the factor prod_k |d_k|^2 does not depend on the focus. The exact 3-periodic
  orbit through P1 = (aX, Y) (b = 1) is built as in ../elliptic-billiard-n3 and re-verified (confocal caustic,
  P2 on E, P2P3 tangent). A weight tracker bounds the X-degree of the uncancelled numerator of lhs - rhs by
  Wx = 1776; the identity is then checked exactly (a symbolic) at the 1777 integers X0 in [-889, -2] u [2, 890].
  See the header of the script for why this is a proof (no domain property of the quotient ring is needed).
- `out_*.txt`: the four chunks of the run. `prove_k606_n3.py`: an earlier variant (a specialized; its degree
  bound, 8816, was too large to finish) kept for reference only.
