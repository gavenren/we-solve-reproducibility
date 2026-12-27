# N = 4 elliptic-billiard invariants

- `prove.py`: exact symbolic reduction for k804,b, k806,b and k406,b. `prove_out_f1.txt` is the completed output for the focus f1. Focus f2 follows by reflection in the y-axis. The direct k406,b area-centroid identity was too slow, so it is proved instead in `prove_k406b_c2.py` (output `prove_k406b_c2_out.txt`) through the quadrilateral identity C2 = (sum of vertices - X)/3, where X is the intersection of the diagonals.
- `check_numeric.py` / `check_numeric_out.txt`: numerical checks on five ellipses. They cover the reflection law with signs, the common caustic, all the invariants, the k812,b concyclicity determinant and the sign pattern of the cosines, and the sizes of the denominators.
- k812,b needs no computer algebra. Reciprocation in a circle about a focus maps a conic with that focus to a circle, so the polar polygon is cyclic.
