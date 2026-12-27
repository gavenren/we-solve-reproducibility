# Independent check of We-Solve issue #933 (spin-2 two-purity recurrence obstruction)

- `ground.py n...` computes the ground energy of the periodic spin-2 ring H = sum S_i.S_{i+1} in the zero-magnetization sector. It runs Lanczos (scipy eigsh) and then gives a Collatz–Wielandt enclosure in the sublattice-rotated basis, where the off-diagonal entries are nonpositive. The code was written from scratch and does not use the submitter's code. The enclosure uses floating point, not interval arithmetic.
- `out4-10.txt` and `out12.txt` hold the results for n = 4, 6, 8, 10 and 12. The 12-site sector has 19,611,175 states.
- `inequalities.py` and `inequalities_out.txt` check the analytic constants with exact rationals where possible: F(9/16), (33/50)^2/(3/4) < 2 - sqrt 2, F(2 - sqrt 2) = 3/4, the maximizer x = 1/72 and the 25th-power comparison, the three-site minima 0, -3, -6, -8, -10, and the delta bounds.
- `small_step_934.py` and `small_step_934_out.txt` check the terminal small-step lemma options and the symmetric doubling inequality in Section 5 of issue #934, using 50-digit mpmath and exact sympy polynomials.
