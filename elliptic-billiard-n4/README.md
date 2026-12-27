# N = 4 elliptic-billiard invariants

- `prove.py`: exact symbolic reduction for k804,b, k806,b and k406,b. `prove_out_f1.txt` is the completed output for the focus f1. Focus f2 follows by reflection in the y-axis. The k406,b area-centroid identity did not finish within the time budget, so that item is NOT proved here.
- `check_numeric.py` / `check_numeric_out.txt`: numerical checks on five ellipses. They cover the reflection law with signs, the common caustic, all the invariants, the k812,b concyclicity determinant and the sign pattern of the cosines, and the sizes of the denominators.
- k812,b needs no computer algebra. Reciprocation in a circle about a focus maps a conic with that focus to a circle, so the polar polygon is cyclic.
