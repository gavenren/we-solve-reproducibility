# Elliptic billiard, N = 3: invariant k908,b (equal pedal areas of the two focus-inversive triangles)

Record: We-Solve prb_0b840c7f985c442680c0fa3b0a7f8387 (Reznik–Garcia–Koiller, arXiv:2004.12497, Table 9 / k908,b;
stated as "Observation 1" in Garcia–Reznik arXiv:2012.03020).

Notation: E: x²/a²+y²/b²=1, foci f1=(-c,0), f2=(c,0); 3-periodic caustic x²/A+y²/B=1 (A,B as in the scripts);
P=(P1,P2,P3) the orbit; Q = I_F(P) its unit inversion about a focus F; cr_i(F) = (P_i-F)×(P_{i+1}-F); L_i = |P_iP_{i+1}|.

Reduction (elementary):
* Lemma 1. Line Q_iQ_{i+1} is the inverse of the circle (F,P_i,P_{i+1}); the foot H_i of the perpendicular from F is
  the inverse of the antipode of F on that circle, which gives H_i - F = (cr_i/L_i²)·rot90(q_i - q_{i+1}), q_i = Q_i-F.
* Lemma 2. For a triangle (q_i-q_{i+1})×(q_{i+1}-q_{i+2}) = 2A(Q) for every i, so
  A_ped(F) = A(Q)·(k1k2+k2k3+k3k1), k_i = cr_i/L_i².
* Lemma 3. Each side is tangent to the caustic, and the product of the focal distances to a tangent line is B, so
  cr_i(f1)·cr_i(f2) = B·L_i² (proved exactly in the script). Substituting into Lemma 2 gives
  A_ped(f1) = 2·A·B²·A_1^† / ∏_i cr_i(f2),   A_ped(f2) = 2·A·B²·A_2^† / ∏_i cr_i(f1),
  where A is the orbit's signed area (use k_i(f2) = B/cr_i(f1) and Σ_i cr_i(F) = 2A). Hence k908,b ⇔ A_1^†·∏cr_i(f1) = A_2^†·∏cr_i(f2).

Files:
* check_n3.py — floating-point checks of the orbit construction, of Lemmas 1–3 and of the final identity.
* prove_908b_final_b1.py — exact proof (python-flint 0.9.0), normalized to b = 1 (scaling E by k multiplies both
  pedal areas by k^-2: inversion of the scaled picture is k times an inversion of radius 1/k, i.e. a homothety of
  ratio 1/k² about the focus). It proves exactly: the caustic is confocal, P2 lies on E, the third side P2P3 is
  tangent to the caustic, Lemma 3 on all three sides, and the reduced identity. For the last step the numerator N of
  lhs - rhs is reduced modulo c²=a²-1, dl²=a⁴-a²+1, Y²=1-X², S²=S2 after specializing X; its coefficients in the
  basis of 16 squarefree monomials in (S,Y,dl,c) are polynomials in (a,X) of X-degree ≤ W = 586 (weights X,Y,S → 1),
  and they vanish at the 587 values X = 2..588, hence identically. A negative control (lhs - 2·rhs) is nonzero.
  Output: prove_908b_final_b1_out.txt (about 15 min).
* prove_908b_final.py — same with b symbolic; its last step (full cross-multiplication) did not finish and is not used.
* Earlier, slower routes (prove_908b.py sympy; prove_908b_flint*.py, prove_908b_k*.py) are kept only as history;
  they did not finish (memory/time) and are not used for any claim.
* pit_908b.py — abandoned first attempt at the last step (weight bounds without cancellation were far too large); not used.
