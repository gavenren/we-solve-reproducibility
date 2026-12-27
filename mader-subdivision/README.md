# Mader's subdivision conjecture: checks for arXiv:2612.22664

Chang, Cheng, Wang and Wei, *A Proof of Mader's Subdivision Conjecture*, arXiv:2612.22664v1 (14 Dec 2026), prove that every digraph with minimum outdegree at least 27k^4 contains a subdivision of the transitive tournament TT_k. The paper says the proof was developed with ChatGPT and then checked by the authors. It points to a Lean 4 formalization at github.com/shuowei30/Mader-Subdivision-Conjecture.

`check.py` (Python 3, standard library only) checks:

1. The parameter arithmetic of Section 4 exactly: alpha(1-k sqrt(eta)) 27k^4 >= k, p*(root) >= k, and lambda eta^2/(2 alpha) = 3/10 = 1 - beta.
2. The lower-bound construction of Section 5 by exhaustive search. The doubled K_{4,4} has no TT_5 subdivision and the doubled K_{5,5} has no TT_6 subdivision. One size up, both have one.
3. Lemma 2.1 on 3000 random small instances: whenever the total cost is below 1/2, a system of pairwise disjoint representatives exists.

Output is in `out.txt`; the run takes about 2 minutes.

The Lean repository was read as text only. It was not built or run here. At the time of reading it held one file, Mader.lean (2040 lines, sha256 372bf322...cbd6f), with no `sorry`, `admit`, `axiom`, `opaque`, `unsafe` or `native_decide`. `Mader.main` is stated for finite nonempty loopless digraphs with 27k^4 distinct out-neighbours per vertex. `HasTT` asks for injective branch vertices, arc-by-arc paths between them, internal vertices off the branch set, and pairwise disjoint interiors. The repository's CI checks that `Mader.main` uses only the standard axioms.

These are finite and arithmetic checks only. They are not a verification of the theorem.
