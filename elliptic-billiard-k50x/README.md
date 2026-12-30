# Elliptic-billiard invariants k501, k502 (odd N, winding number one)

Records: k501 `A/A_K` (billiard P), k502 `A'/A'_K'` (outer polygon P'); K = Steiner curvature centroid, weights sin 2θ_i.

Proof outline (see the We-Solve issues for the full text):
1. Steiner: A_M = A_O + L·M − (sw/8)|M|², sw = Σ sin 2θ_i, L = ¼ Σ sin 2θ_i P_i; K is the critical point and
   A_K = G/sw with G = A_O·sw + 2|L|².  So A/A_K = A·sw/G.
2. In the Jacobi parametrisation (u_0 the orbit parameter) all quantities are rational in vertex coordinates, hence meromorphic;
   G is elliptic for <δ/2, 2iK'>, sw for <δ/2, 4iK'> (antiperiodic under 2iK').
3. Poles can only come from isotropic sides or vertices at infinity. The only isotropic-side class is u_0 ≡ α = iK'+K−δ/2.
4. `k501_k502_check.py` (python-flint, exact over Q(k,s)[c,d], s,c,d = sn,cn,dn(δ/2), caustic normalised to (1,k')):
   - at u_0 = α: sw, L_x, L_y, A_O have simple poles; the ε^-2 coefficient of G vanishes  ⇒ G constant;
   - vertex at infinity (sn pole) and, for P', the degenerate (coincident) side: no principal part.
5. sw has simple poles only where G_1(u_0+δ/4) has them (#1527 quarter-shift lemma) ⇒ sw ∝ 1/A, so A·sw is constant; the same for P' since A' ∝ A.

Files: `alg.py` (exact algebra + truncated Laurent series), `k50x_generic.py` (points, Jacobi series, quantities),
`k501_k502_check.py` + `_out.txt`, `numeric_check.py` + `_out.txt` (40-digit numerics, N = 3,5,7,9, two ellipses; also shows
that for the inner polygon P'' (k503) the ratio is constant but sw''·A'' and G'' are not, so this argument does not cover k503).
Run: `python k501_k502_check.py 10` in a venv with python-flint 0.9 (about 12 minutes).
