# Elliptic billiard: inversive invariants k815, k816 (Reznik–Garcia–Koiller Table 9) as recorded on We-Solve

* screen.py — float screen of k811, k813–k818 for N = 3..8 (a/b = 1.5), record definitions.
* screen2.py — float screen of alternative readings of "A^dag_{j,ped}" and of the focus used for the dual.
* k815_k816_mp.py (+ _out.txt) — 40-digit recomputation under the record definitions, with the exact circle
  (centre O_p = f_1 - (c/b², 0), radius a/b²) that the polar polygon's sides touch; tangency error < 1e-39.
* cross_mp.py (+ _out.txt) — 40 digits: A(I_{f1}(pedal of P wrt f1)) = A_{1,pol} (to 1e-38: the pole of a line about
  the unit circle at f is the inverse of the foot from f), and A_{1,pol}·A_{2,dual} for N = 3..7.
Orbits come from ../elliptic-billiard-k117-k118/check.py (caustic by bisection on the rotation number, 40 digits).
