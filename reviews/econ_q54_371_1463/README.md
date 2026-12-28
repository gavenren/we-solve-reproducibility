# Independent checks of We-Solve issue #1463 (ECON-Q54-371, attempt by mimaowang)

- `props_check.py`: Proposition 1 (support functions of the joint-law set of (E D_0..E D_n),
  by LP over 2^n states, equal those of the triangular-table image, 150 random cases n=2..5,
  ties included); Proposition 2 (LP min/max of each E D_r equal formula (3); the floor and
  common-uniform constructions attain all endpoints simultaneously, 300 cases n≤6).
- `entrant_examples_check.py`: formula (6) by brute force (3000 cases, ties and zero costs),
  the two-table sharp bounds for E[X_e φ(Z_r)] vs LP over joint laws (200 cases), and the
  worked examples of Sections 4 and 5.
Not checked: Proposition 3 and the neighbour test of Section 4.
