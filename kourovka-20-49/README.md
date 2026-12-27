# Kourovka 20.49: independent check of Abdul-Hadi's exponent-240 counterexample (Zenodo 25333241)

Written from the paper's definitions only. The author's C++ verifier and Lean files were not used or run.

- `python3 check_prop5.py`, about 5 s; output in `out_prop5.txt`. It re-implements the finite verification of
  Proposition 5: for all 3916 bad 2-elements q of Q, it builds the costs w_q from the 12-row table, solves for a
  potential P_q on the Cayley digraph of Q (15360 vertices, 180,449,280 directed edges in total), and checks
  P_q(qg) = P_q(g). All pass. It also checks the two scalar facts in the proof of Theorem 1: R0 has order 16, and
  (R0^2 R1)^3 has order 8. As a negative control, changing one bit of the table makes 3600 of the 3916 cases fail.
- `python3 check_lemma2.py`; output in `out_lemma2.txt`. It checks Lemma 2's cocycle identity on all 3600 pairs,
  that no nonzero (w,u,lambda) satisfies (1) on all of Q, and that exp Q = 60.
