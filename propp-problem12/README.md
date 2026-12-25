# Propp's Problem 12: sum of the entries of K_n^{-1} for the Aztec diamond

Claim: for Propp's Kasteleyn–Percus matrix K_n (vertical dominoes with the white square on top get -1),
the sum of all entries of K_n^{-1} equals (n+1)^2/2 - 2^(n-1) = (n-1)(n+3)/2 - 2^(n-1) + 2.

The proof gauges K_n to the complex Kasteleyn matrix of Chhita–Young (arXiv:1302.0615, Adv. Math. 2014).
Then the entry sum is -i times their generating function G_n(w,b) (their Theorem 3.1),
evaluated at w = (z, -z) and b = (1/z, -1/z), where z = e^{iπ/4}. At this point all the denominators are nonzero,
the second summand vanishes, and the rest evaluates to i[(n+1)^2 - 2^n]/2.

`check.py` checks the following (output in `check_out.txt`):
- the exact sums for n <= 12 in both colourings
- the gauge identity, entry by entry, for n <= 8
- the transcription of Theorem 3.1 against direct symbolic inversion for n <= 4
- the evaluation of G_n at the gauge point for n <= 12

Transcription note: our copy of (3.3) needed the factor b_1^{2n+2} rather than b_1^{2n} to match direct inversion.
This term is multiplied by (1 + i w_1^2), which is 0 at the evaluation point, so it does not affect the result.
