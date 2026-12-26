# Erdős #361: small-n checks of the Zhuang–Li–Cai–Yang formula (arXiv:2612.28414)

F_c(n) is the largest size of A ⊆ {1..⌊cn⌋} with n ∉ Σ(A). The paper claims
F_c(n) = nΓ_n(c) + o(n), with Γ_n(c) given explicitly by (1.1)–(1.2), and F_c(n) ≥ nΓ_n(c) − 2 for all n.

- `check.py` computes F_c(n) exactly by branch and bound, with subset sums held as a bitset,
  for c ∈ {1/2, 3/4, 1/3, 2/3, 3/10, 2/5} and 4 ≤ n ≤ 30. It also implements Γ_n(c) in exact
  rationals from the paper's definitions (S(d) as a supremum over k < 400).
  Result (`out.txt`): **no violation** of F_c(n) ≥ nΓ_n(c) − 2 in 162 cases.
- `naive.py` cross-checks the branch-and-bound values against plain exhaustive search for n ≤ 22.
  Result (`naive_out.txt`): 0 mismatches.
- `table.py` recomputes, from the formula alone (`table_out.txt`):
  - Table 1: the values and counts of Γ_n(3/10) over one period of 420, namely
    3/20:210, 1/10:140, 3/40:35, 7/100:28, 13/210:6, 3/55:1, which match;
  - S(3/10) = 3/55, S(1/4) = P_5(1/4) = 1/20;
  - Corollary 1.2: Γ_n(3/4) = 5/16 for 6 | n with 4 ∤ n, and 3/10 for 12 | n.

Limits: small n cannot test an o(n) asymptotic. These checks only confirm that the formula is
implemented consistently with the paper and that the all-n lower bound holds for small n. The
105-page proof and its Lean formalisation (github.com/daizisheng/erdos-361) were not checked.
