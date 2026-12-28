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

## k811 (sum of squared side lengths of the dual polygon), all N, winding number one
`k811_check.py` / `k811_check_out.txt`: numerical check of the proof's reduction. The polar polygon is bicentric
(incircle = reciprocal of E, circumcircle = reciprocal of the caustic, both w.r.t. the focus); with unit vectors
u_i to its contact points, Sum w_i^2 = (N - Sum_i u_{i-1}.u_{i+1}) / (2 r^2), and the cosine sum is a combination of
W, W_2, W_3 and Sum t_{i-1} t_i t_{i+1} t_{i+2} in the tangent lengths, all constant by Q. H. Tran, arXiv:2611.20477
(Thm 2.3, Thm 2.4, Prop 7.1). Rows with tau > 1 are failed incircle fits, not data.

## k813, k814 (all N, winding number one)
`k813_k814_check.py`: checks numerically that A_pol = S = r sum t_i, A_dual = (8S/k - rH/k^2)/(8r^2) with
H = sum (t_{i-1}+t_{i+1})(t_i+t_{i+2})(t_i+t_{i+1}), and A_dagger = (1/2) sum h_i h_{i+1} r (t_i+t_{i+2})/k with
h_i = r - l (t_i t_{i+1} - c)/(2dr) (pedal of the polar polygon at the focus = limiting point), and that H/sum t and
A_dagger/S are constant. `k81x_poles.py`: symbolic check (n = 3..12) of the pole condition at Q+ of Tran's elliptic
curve (t_0-degree <= 2, and the t_0^2 coefficient vanishes when t_{-j} = -t_j), which gives F = lambda S.

## k601, k602, k903a
`k601_k602_k903_check.py`: k602 holds identically (product of focal distances to a tangent of the caustic is B);
k601 and k903a are constant for odd N, vary for even N. Proofs use Tran 2611.20477 Thm 2.7(a) (|f A_i| = mu t_i),
Cor. 7.2(a),(d), and for k903a the result A_j^dagger = mu S_j of our k813 report.

## k606 (all N) and k605a (odd N)
`k605_k606_check.py`, `k605_k606_formula.py`, `k605_k606_poles.py`: the pedal areas at f_2 of P and of the outer
polygon are G_A(t)/(2 mu^4 q^3) and G_A'(t)/(4 mu^2 (mu^2-1) q^3) in the tangent lengths t of the bicentric polar
polygon at f_1; these odd cyclic polynomials satisfy the pole condition, so they are constant multiples of S; at f_1
the same holds with S* (conjugate polygon = centrally reflected orbit).

## k806a (all N) and k904a (odd N)
`k806_k904_check.py`: A'_1^dagger (inversion of the outer polygon at f_1) equals the pedal area at f_1 of the contact
polygon of the bicentric polar polygon, (1/2) sum r (t_a+t_{a+1}) g(t_a) g(t_{a+1}); it is a constant multiple of S
(as is A_1^dagger), so A'^dagger/A^dagger is constant for all N, and A'_1^dagger A'_2^dagger ~ S S* for odd N.

## k803 (odd N >= 5)
`k803_check.py`: tangent-length formula for the cosines of the angles of P^dagger and numerical constancy (N != 4).
`k803_poles.py`: residues at the two kinds of special points on Tran's curve vanish (odd N = 5..11; for N = 3 the
pole at Q+ is double and is not handled by this script).

## k603 (all N)
`k603_check.py`: sum q*_1 = mu sum t_{i+1}/(h_i h_{i+1}), h_i = -(l/2dr)(p_i + q), and the identity
D = sum t_{i+1}(t_i t_{i+2} - q)/((p_i+q)(p_{i+1}+q)) = 0, which is equivalent to sum q*_1 = sum q*_2.

## k817 (N = 0 mod 4) and k818 (N = 2 mod 4)
`k817_k818_check.py` (output `k817_k818_out.txt`): the antipedal area at f_1 equals (1/(4 r H^2)) sum F_i in the
tangent lengths of the bicentric polar polygon (H = -l/(2dr)); t_i t_{i+N/2} = q for even N; A^dagger/S is constant;
A_ant/S is constant for N = 2 mod 4 and A_ant*S for N = 0 mod 4 (N = 4..16); the 1/(p+q)^2 coefficient, after pairing
index j with j+N/2, is divisible by p+q (sympy); and near Q+ (t_0 -> infinity) sum F grows like t_0 for N = 2 mod 4
and decays like 1/t_0 for N = 0 mod 4.

## k114 (N = 2 mod 4) and k115 (N = 0 mod 4)
`k114_k115_check.py` (output `k114_k115_out.txt`): |P_i - f_1| = 1/(H(p_i+q)) and
|P'_i - f_1| = 2 sqrt(t^2+r^2)/((mu^2-1)(t^2+q)) in tangent lengths of the polar polygon, the identity
r^2 - l^2 = (mu^2-1) q (sympy), and the constancy of prod(p_i+q) (N = 2 mod 4) and prod(t_i^2+q) (N = 0 mod 4).

## k805 (N = 2 mod 4)
`k805_check.py` (output `k805_out.txt`): the billiard area as a sum of kite terms in the tangent lengths of the polar
polygon, A = sum (x+y)((x^2+y^2) - mu^2 (x-y)^2)/(4 mu^2 h_i x^2 y^2), and the constancy of A/S and A/A^dagger for
N = 2 mod 4 (variation for other N).

## Even N: k804,a, k403,b, k404, k607-k610
`even_n_check.py` (output `even_n_out.txt`): the identity (1+mu^2) r^2 = (mu^2-1)(q+k) (sympy), A*S and A*A^dagger
constant for N = 0 mod 4, the focal pedal area a constant multiple of S for even N, pedal*antipedal (N = 0 mod 4) and
antipedal/pedal (N = 2 mod 4) constant, the billiard-area function tending to 0 at Q+ for N = 0 mod 4, and the
f_1/f_2 ratios of k607-k610 equal to 1 for even N together with the central symmetry of P, P', P''.

## k120 (all N)
`k120_check.py` (output `k120_out.txt`): sum_i cos(angle P_i f_1 P_{i+1}) = N - 2W/k with W = sum t_i t_{i+1}.

## k110 (even N)
`k110_check.py` (output `k110_out.txt`): the contact-polygon area A'' in tangent lengths of the polar polygon,
R^2-|Of_1|^2 = mu^2 q, A'' = lambda S for N = 0 mod 4, A''*S constant for N = 2 mod 4, A*A'' constant for even N, and
the A'' function near Q+ (pole for N = 0 mod 4, zero for N = 2 mod 4).

## k107 / k108 (corrected forms, #1480 / #1481)

`k107_k108_check.py` (output `k107_k108_out.txt`) checks: P'_i = diag(a²/a_c², b²/b_c²) P''_i; Π sin(θ_i/2) = const · Π(t_i+t_{i+1})/Π t_i; Π(t_i+t_{i+1}) / (Σ t)² constant for even N; A'/(A Π) constant for N ≡ 0 mod 4 and A' Π / A constant for N ≡ 2 mod 4. The proof is in `../comments/k107_k108_proof.md`.

## k203a, k204, k303a, k304 (pedal areas from a fixed point, even N)

`k2xx_k3xx_check.py` (output `k2xx_k3xx_out.txt`) checks Steiner's pedal-area formula about the centre for P and P' (even N), the tangent-length formulas for Σ sin 2φ_i and Σ sin(φ_i+φ_{i+1}), that these sums, the focal pedal areas and the pedal areas from several fixed points are constant multiples of the focal polar area S, and the four record quantities. `k2xx_k3xx_poles.py` (output `k2xx_k3xx_poles_out.txt`) gives the Laurent expansions at Q+ (no double or triple poles).

## k807-k810 (midpoint polygons)

`k807_k810_check.py` (output `k807_k810_out.txt`) checks the Jacobi parametrization P_i = (a sn u_i, b cn u_i), P''_i = (a_c sn(u_i+δ/2), b_c cn(u_i+δ/2)) with m = c²/a_c², the midpoint-area formula S(mid W)/S(W) = 1/2 + ρ/4 for W = P and P'', A''/A = a_c b_c/(ab) for odd N, and the four record quantities.

## k203b / k303b (odd N, M = O)

`k203b_k303b_check.py` (output `k203b_k303b_out.txt`) checks the quarter-shift lemma G1(u) G1(u+δ/4) = const (odd N), the identities L = c G1 and L' = c' G1(·+δ/4), the Jacobi formulas for A_O and A'_O against the true pedal areas, the record quantities, and (mpmath) that α = iK'+K−δ/2 is a common zero of g(u), g(u+δ) and D1.

## k403a (odd N, M = O)

`k403a_check.py` (output `k403a_out.txt`; uses `antipedal_helper.py`) checks A*_O / G1(u0) and A_O / G1(u0+δ/4) constant, the behaviour at the zeros of D1 (coincident vs antipodal vertices), D2(iK'−δ) = 0, and A_O A*_O constant.

## k701-k703 (evolute polygons)

`k701_k703_check.py` (output `k701_k703_out.txt`) checks the eccentric-angle circumcentre formula, that P' lies on the ellipse (a²/a_c, b²/b_c) with the same Jacobi parameter as P'', the identity sn(iK'+x) + i cn(iK'+x) = (1+dn x)/(k sn x), and that A_ev/A, A'_ev/A', A''_ev/A'' are constant for N = 5..12.
