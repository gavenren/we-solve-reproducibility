# Small-group searches for open Kourovka problems (GAP 4.12, SmallGrp)

- 14.44 `k14_44.g`: k(G) <= k(A)k(B) for coprime factorizations G = AB, over all Hall pairs.
  Outputs `k14_44_out.txt` (orders <= 500) and `k14_44_1000_out.txt` (501..1000 except 768). No counterexample.
- 21.109 `k21_109.g`: dl(G) <= |Cod(G)| - 1 for solvable groups with dl >= 3 (outputs for <= 255, <= 511,
  512..1000 except 512 and 768); `k21_109_dl2.g`: the dl = 2 case (run for orders 1..200 as a check of the lemma that a nonabelian solvable group has at least 3 codegrees, output `k21_109_dl2_1to200_out.txt`); `k21_109_eq.g`: list of equality cases.
- 18.56 `k18_56.g`: 2-groups with [H : H_G] <= 2 for all H; is there an abelian subgroup of index 4?
  Orders 4..128 in `k18_56_out.txt`; order 256 in `k18_56_256.g`.
- 15.95 `k15_95.g`: transitive p-groups of degree 4, 8, 9, 16, 25, 27 (degree 32 is not in the installed
  library, so the run stops there). 14 groups satisfy the hypothesis; none has exponent > p.
- 15.3 `k15_3.g`: solvable groups with two faithful nonlinear irreducible characters whose product is
  irreducible. Complete for orders <= 500 (`k15_3_out.txt`; the run was stopped during order 576):
  8371 groups with a faithful nonlinear irreducible character, no example. `k15_3_control.g`: the same
  test finds Isaacs's example in SL(2,5) and nothing in SL(2,3).
