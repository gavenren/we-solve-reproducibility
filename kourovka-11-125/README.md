# Kourovka 11.125: symbolic checks for Ma–Yang, arXiv:2612.25883, §4

`check.py` (pure Python) works over F4 for m = 2, 3. It verifies:
- the commutator identity (4.1), [X_i(c), Y_j(d)] = (1 + cd x_i y_j)I;
- that the X- and Y-families consist of commuting involutions;
- the conjugation formulas T_a X_i(c) T_a^{-1} = X_i(λc) and T_a Y_j(c) T_a^{-1} = Y_j(μc);
- that the iterated commutator [h, z2, …, zm] equals x1y1…xmym·e1 ≠ 0 (so the class is at least m);
- that T_{a0} = diag(ω, ω²) on M.

The nilpotency theorem (Thm 1.1, via Berger's theorems) is not checked computationally.
