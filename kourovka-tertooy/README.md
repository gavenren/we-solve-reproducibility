# Kourovka 20.28 and 10.27(a): rechecks of S. Tertooy's counterexamples

Sources: S. Tertooy, *A counterexample to Kourovka Notebook problem 20.28*, Zenodo 25308522, and *... problem 10.27(a)*, Zenodo 25308451 (both 16 Dec 2026). `check.g` (GAP 4.12 with SmallGrp) is my own independent code. It runs in about 5 s; the output is in `out.txt`.

- **20.28.** Take G = <SL(2,p), λI> inside GL(2,p) with λ² = −1, for p = 5 and p = 13. G has the same set of class sizes as SL(2,p) = H(PSL(2,p)), and |G| = 2|H|. Z(G) is cyclic of order 4, while Z(H × C2) has exponent 2, so G is not H × A for any abelian A. For both p, the script also confirms that H is perfect, H/Z(H) ≅ PSL(2,p), and the Schur multiplier is C2, so H is the universal cover.
- **10.27(a).** In G = A5 × C2 with t = ((1,2)(3,4), c), the hypotheses hold but |t^G| = 15 and |D| = 30. An exhaustive search of all groups of order at most 120 (every involution class) finds exactly one counterexample, SmallGroup(120,35) ≅ C2 × A5.
