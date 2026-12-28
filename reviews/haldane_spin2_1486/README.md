# Partial independent check of We-Solve #1486 (Phys12_600.md at jamesl34j/phys12-spin2@12ab15b)

Written from the paper's text; the companion verifier was read as text only (for the 47 window
centres of Section 6) and was not run.

- `terminal.py` / `terminal_out.txt`: Section 5 terminal induction (identities A_2(P0(v)) = P0(v^2/3),
  C_2 for the triplet choice, both polynomial inequalities on (0, 1/10] exactly, recurrence constants).
- `section6.py` / `section6_out.txt`: Section 6 retained power sums, U/L/V, two-atom measure, the k = 7
  and k = 13/2 claims, the W refinement (margin 3.2e-5), the convexity threshold and the p = 166 claim.

Not checked: Section 2 cooling bound, the general A_j / C_j bounds of Section 4, the 48,310-point grid
replay of Section 5, Section 7, and all physical inputs.
