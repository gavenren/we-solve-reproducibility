# Gotsman–Linial conjecture: check of Chapman's degree-2 counterexamples

`check.py` builds, for odd n = 5, 7, ..., 15, the degree-2 polynomial threshold
function from B. Chapman, *The Gotsman–Linial Conjecture is False* (SODA 2018,
arXiv:2108.02288, Lemma 3.3 and Theorem 3.2), and the conjectured extremal
symmetric function f*. It counts dichromatic hypercube edges by brute force.
Output is in `check_out.txt`: Chapman's function has strictly more dichromatic
edges (hence larger total influence) than f* in every case, starting with 51 > 50 at n = 5.

Run: `python3 check.py` (Python 3, standard library only, a few seconds).
