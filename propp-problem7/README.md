# Propp, Enumeration of Matchings, Problem 7: check of Fischer's moments of inertia

`moments.py` computes exactly (rational arithmetic) the horizontal and vertical moments of inertia, about the
hexagon's centre, of the horizontal-lozenge probabilities for uniformly random lozenge tilings of the a,b,c
hexagon. It uses the plane-partition bijection and a row-transfer count. It compares the results with
I. Fischer, "Moments of inertia associated with the lozenge tilings of a hexagon", Sém. Lothar. Combin. 45 (2001) B45f,
arXiv:math/0012126, Theorem 1.

Units: x is measured in units of sqrt(3)/2 and y in lozenge side lengths. Fischer's horizontal moment equals our H,
and her vertical moment equals 4V (her vertical coordinate is twice the Euclidean one).

Run `python3 moments.py 7`: 343 triples with a,b,c <= 7, 0 mismatches (output in out.txt, about 1 minute).
Apache-2.0.
