# Kourovka 21.4 / 17.41: small-group check (context for Yang–Yang–Zhong, arXiv:2612.39620)

`check.g` (GAP 4.12): for 26 almost simple groups G of order ≤ 40320 (A5…S8, PSL(2,q) q≤27 with some PGL/PΓL, PSL(3,3), PSU(3,3), M11, PSL(3,4)), it finds the maximal solvable subgroups up to conjugacy. That is enough, because a regular tuple stays regular on passing to subgroups. For every multiset of five such classes it finds g2..g5 in the socle with H1 ∩ H2^g2 ∩ … ∩ H5^g5 = 1, using random search (400 tries).
- Result: every 5-multiset is regular in every group tested (out.txt).
- Four do not always suffice. Random search found no regular orbit only for S4≀S2 ×4 in S8 (the known example) and for one quadruple in PSL(3,3).
- `psl33.g` settles the PSL(3,3) case exhaustively. With P, L the two classes of order 432 (point and line stabilisers), {P,P,L,L} has no regular orbit; the other four multisets do.

This is a small-case sanity check only. The 98-page proof was not checked.
