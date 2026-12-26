# Kourovka 19.90(b) (and 14.43): checks for Li–Nasybullov–Gong, arXiv:2612.14315

The groups are G_n(T) = ⟨1 + x_S X : ∅ ≠ S ⊆ [n], X ∈ T⟩ ≤ GL_3(R_n), where
R_n = F_2[x_1..x_n]/(x_i²) and T is one of the Lie algebras L = ⟨e,f,h,u,v⟩, N = ⟨h+e+u, h+f+v⟩
(abelian) or M = ⟨u,h,v⟩ (nilpotent of class 2), with L = N ⊕ M.

`check.g` realises R_n by its regular representation, so that G_n(T) is a group of
(3·2ⁿ)×(3·2ⁿ) matrices over GF(2). For n = 1, 2 it computes, in GAP (`out.txt`):
- |G_n(L)| = 2^{5(2ⁿ−1)};
- G_n(N) ∩ G_n(M) = 1 and |G_n(N)||G_n(M)| = |G_n(L)|, so the factorisation is exact;
- G_n(N) is abelian, and G_n(M) has class 2 for n = 2;
- for n = 2, the Smoktunowicz–Vendramin skew brace on G_2(L) = G_2(N)G_2(M) satisfies the
  brace identity on 300 random triples, and its multiplicative group G_2(N) × G_2(M) has class 2.

Discrepancy found: GAP gives derived length 1 for n = 1 and 2 for n = 2, whereas Theorem 1(iii)
states ⌊log₂ n⌋, which is 0 and 1. The paper's own proof (G^{(k)} = H_{2^k}, which is nontrivial
iff 2^k ≤ n) gives derived length ⌊log₂ n⌋ + 1. This is an off-by-one slip that does not affect the
conclusions: the derived length is still unbounded, so the infinite product of the braces has a
non-soluble additive group and a multiplicative group of class 2.

n = 3 (|G| = 2^35) was not finished in the time available.
