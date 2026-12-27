# Erdős #985: least prime primitive root below p

`check.py` (Python 3, standard library, under 1 s) computes the least prime primitive root g^(p) for every prime p up to 10^6.

- **(a)** All 405 odd primes p ≤ 2791 have a prime primitive root q < p. The largest value is g^(2791) = 53, which is above sqrt(2791) − 2 ≈ 50.83.
- **(b)** For 2791 < p ≤ 10^6, the GRH bound of McGown–Treviño–Trudgian (2016), g^(p) < sqrt(p) − 2, holds in every case. This is only a sanity check of the bound in a range, not a proof of it.

The full answer uses GRH for Dirichlet L-functions, which is claimed proved (a Lean proof by Alpöge, 2026; a written account by B. Liu, arXiv:2611.38136). Together with MTT16, that covers all p > 2791. The same argument is in G. Zhou, X. Wang, Zenodo 25456592.
