# Finite power-semigroup isomorphism problem: check of the Li–Tringali–Wang counterexample

Source: L. Li, S. Tringali, C. Wang, *On the isomorphism problem for finite power semigroups*, arXiv:2612.29842v1 (18 Dec 2026). The paper says AI was used to find the first draft; the AI is not named.

`check.py` (pure Python, ~8 s) rebuilds everything from scratch:
- the two Klein-four actions on {1..6} and the counts |S(H)| behind Lemma 2.1 (32, 8, 8, 8, 8 for both);
- an explicit equivariant bijection f of 2^X with f(∅)=∅;
- the 93-element 3-nilpotent semigroups S_α, S_β (associativity checked on all triples);
- non-isomorphism through the Lemma 3.1 invariant (class sizes [2,2,8] vs [4,4,4]);
- the map Φ of §4, its inverse, and Φ(Y·Z)=Φ(Y)·Φ(Z) on 60,000 random pairs (empty set included) plus all 4096 pairs (A(Y),B(Y)) with Z=P∪Q. The τ-correction is a non-trivial transposition in 11,160 cases, so that part of the map is exercised.

This is a randomized check of the homomorphism property, not an exhaustive one (2^93 subsets). The paper's §4 proof was read in full and is a coordinate-by-coordinate verification.
