# Kourovka 17.112 (a),(b): brute-force check on small simple groups

`check.g` (GAP 4.12, about 3 min) covers 24 nonabelian simple groups of order ≤ 32736: PSL(2,q) for q ∈ {4,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37}, A7, A8, PSL(3,3), PSL(3,4), PSU(3,3), PSU(4,2), M11 and Sz(8).

For every proper nontrivial subgroup A (up to conjugacy), it tests the definition directly: for every subgroup B there must be x with AB^x = B^xA. It runs over double cosets N(B)\G/A and tests whether |⟨A,B^x⟩|·|A∩B^x| = |A||B|. For each G-permutable A it then tests hereditary permutability in every intermediate subgroup E (with x ∈ E).

Results (out.txt):
- **Part (a).** A proper nontrivial G-permutable subgroup exists exactly in the groups predicted by Zhang (arXiv:2610.12329, Thm 1.1): PSL(2,q) with q ≢ 3 (mod 4), and Sz(8). There are 24 of 24 agreements. In each case the only such subgroups are the involution class (|A|=2), as Thm 1.2 says.
- **Part (b).** None of these is hereditarily G-permutable, consistent with Zhang (arXiv:2610.12295).
