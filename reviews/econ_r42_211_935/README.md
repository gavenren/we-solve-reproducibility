# Independent checks of We-Solve issue #935 (ECON-R42-211, attempt by mimaowang)

- `thm1_lp.py`: Theorem 1. Worst-case expected receipts computed by LP over the 16 storm
  states (per-state dispatch solved exactly by LP) match u(2+y) and u(2+y)+e·min{c/2,cℓ,y}
  on 400 random admissible parameter sets (max error 9e-16). The three sharpness laws are
  checked exactly (fractions). The Section 2 numerical example is reproduced.
- `identity_check.py`: the indicator identity in the proof, all 16 states.
- `thm2_check.py`: Section 3. LP over the 32 outage patterns gives exactly [7/20,3/8] for each
  q_X, all 8 cube corners are jointly feasible; the four-experiment mixture reproduces the 15
  probabilities and q_X=3/8−s_X/4 exactly; the panel realizes every decision list strictly
  (margin ≥ 1/8) for m=1..7, and the common-cost formula holds exactly.
