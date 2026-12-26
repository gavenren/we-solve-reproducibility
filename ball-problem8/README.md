# Ball's Problem 8 (uniqueness of smooth equilibria): checks for Horák–Kružík, arXiv:2612.37925

`check.py` independently checks the explicit parts of Theorem 1.1 of
M. Horák and M. Kružík, *Non-uniqueness of smooth equilibria for the pure displacement
problem of strictly polyconvex elasticity on a ball*, arXiv:2612.37925v1 (22 Dec 2026).

Results (`out.txt`):

1. For the helix y(r,t,z) = (r cos t, r sin t, kt+z) with general k and ε: det Dy = r and
   Div DW_q(Dy) = 0 symbolically (Lemma 2.2), with W_q = |F|²/2 + (ε/2)|cof F|² + J²/2.
   On the ball of radius 35 about (80,0,0) this gives 45 ≤ det Dy ≤ 115.
2. Lemma 4.1 (j₁ = cof Dy : Dv = A for the explicit three-component field (11)) holds symbolically.
3. The exact second variation Q(v) = ∫ D²W_q(Dy)[Dv,Dv] (k = 12, ε = 10⁻⁶), computed by
   Gauss–Legendre quadrature on the box B, without using the paper's identity (10) or bound (12):
   Q/N² = −0.53779, stable from a 24×48×24 grid to a 40×80×40 grid, where N² = ‖v⊥‖².
   The paper proves the weaker Q/N² < −0.23 and its explicit constants give −0.23266.
   So the helix is not a local minimiser.
4. The one-dimensional norm ratios d₁, d₂, P₀ and the constants h₀, c_r, c_t, c_z of Section 4
   are reproduced.

Not checked: the bifurcation part (Sections 5–8: Rellich identity, Lyapunov–Schmidt
reduction in H⁴, regular crossings, existence of a conjugate parameter s₁ ≈ 0.172), which
gives the second equilibrium. That argument was read but not verified line by line.
