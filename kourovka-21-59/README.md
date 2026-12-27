# Kourovka 21.59(a): checks for Bian–Yang, arXiv:2612.04755

Both scripts use GAP 4.12 with CTblLib. Run them as `gap -q < file.g`.

- `lem.g` (output in `lem_out.txt`) checks Lemma 2.1 in the cases CTblLib has, PSL3(4) and PSL3(7), where ℓ = 3 divides q − 1. In both, the diagonal automorphism of order 3 permutes the conjugacy classes of S with exactly one orbit of length 3 and fixes every other class. This is the mechanism behind the theorem. The theorem itself needs ℓ ≥ 5 and q = p^ℓ, and those groups are far too large to compute with.
- `scan.g` (output in `scan_out.txt`) is a side check. It takes every character table in CTblLib of order below 10^13 that has a unique, non-prime-power minimal normal subgroup: 271 tables, all almost simple or with socle S^k. It then compares degree multisets among tables of the same order. No two of these tables share a degree multiset. So the library holds no smaller counterexample than the paper's, which is consistent with the paper's groups being huge.
