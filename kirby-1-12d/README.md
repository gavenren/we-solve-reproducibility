# K3 Problem 1.12(d): check of Ren's chirally cosmetic knots

Independent numerical re-check of Q. Ren, *Families of cosmetic surgeries*, arXiv:2604.02672, Section 4 (Theorem 1.5).

`check.py` takes the 48-crossing PD code of the 3-component link L from the paper. It uses SnapPy 3.3.2 from PyPI, without Sage, so no verified (interval) computations were done. It:

- confirms three components, zero linking numbers, and that each 2-component sublink has free fundamental group of rank 2 (consistent with Brunnian);
- confirms that the hyperbolic structure on S^3 \ L is found (volume 55.8977...) and that SnapPy's unverified symmetry group is Z/6;
- for q = 10 (`out.txt`) and q = 15 (`out15.txt`), fills L2 and L3 with slopes ±1/q (all four sign choices). Each filling is still S^3, because L2 ∪ L3 is an unlink. This gives the exterior M of a knot K ⊂ S^3, with H1(M) = Z. The script then compares M(1/q) and M(-1/q).

Results: with opposite signs on L2 and L3, as in Ren's construction (φ³ negates slopes), the volumes of M(1/q) and M(-1/q) agree to 12 digits. For q = 10, SnapPy's `is_isometric_to` reports the two closed manifolds isometric. With equal signs, the volumes differ at about 1e-8 to 1e-9. The symmetry group of S^3 \ K is trivial and not amphicheiral (unverified). All solutions have positively oriented tetrahedra.

The isometry test does not report orientation. The isometry is orientation-reversing because Ren's φ is. An orientation-preserving one would be a purely cosmetic pair ±1/q on a knot in S^3, which the Floer results Ren cites rule out (they leave only {2, −2}).

Run: `python check.py 10` (about 1 minute; SnapPea sometimes crashes in canonize and the script catches that).
