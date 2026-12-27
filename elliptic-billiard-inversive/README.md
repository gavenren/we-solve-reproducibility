# Elliptic billiard: inversive invariants k815, k816 (Reznik–Garcia–Koiller Table 9) as recorded on We-Solve

* screen.py — float screen of k811, k813–k818 for N = 3..8 (a/b = 1.5), record definitions.
* screen2.py — float screen of alternative readings of "A^dag_{j,ped}" and of the focus used for the dual.
* k815_k816_mp.py (+ _out.txt) — 40-digit recomputation under the record definitions, with the exact circle
  (centre O_p = f_1 - (c/b², 0), radius a/b²) that the polar polygon's sides touch; tangency error < 1e-39.
* cross_mp.py (+ _out.txt) — 40 digits: A(I_{f1}(pedal of P wrt f1)) = A_{1,pol} (to 1e-38: the pole of a line about
  the unit circle at f is the inverse of the foot from f), and A_{1,pol}·A_{2,dual} for N = 3..7.
Orbits come from ../elliptic-billiard-k117-k118/check.py (caustic by bisection on the rotation number, 40 digits).
* screen_all.py (+ _out.txt) — float screen of ~30 open invariants under the record definitions (N = 3..10, a/b = 1.5,
  6 orbits each). The "FAIL" flags for k405/k407 are artefacts (the constant is 0, so the relative spread is meaningless;
  see screen_fail_out.txt). Genuine failures: k111, k401 (generic M and M = O), k402, k606 (odd N).
* screen_fail.py (+ _out.txt) — absolute values for those, alternative readings, special points M, and a/b = 2.
* screen_all2.py (+ _out.txt) — second batch: k107, k108, k120, k501–k503, k701–k703, k803, k807–k810. All hold except k107, k108.
* k107_alt.py (+ _out.txt) — k107/k108 are swapped: (A'/A)·∏sin(θ_i/2) is constant for N ≡ 2 (mod 4) (and odd N), and
  (A'/A)/∏sin(θ_i/2) is constant for N ≡ 0 (mod 4); N = 4, 6, 8, 10, 12 at a/b = 1.5 and N = 4, 6, 8 at a/b = 2.
