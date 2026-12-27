# Kourovka 15.98: recheck of Ferudun's order-2304 counterexample

Source: A. Ferudun, *Minimal non-F-groups with Sylow residual and the unitary groups PSU(3,p^{2n})*, Zenodo 23544530 (21 Oct 2026), Theorem 4.2.

`check.g` (GAP 4.12, about 45 s) rebuilds the example directly from the note's definition. P is the set F64 × F4 with product (v,w)(v',w') = (v+v', w+w'+Tr_{F64/F4}(v v'^2)), and h acts by (v,w) ↦ (ζv, ζ³w) with ζ of order 9. It checks the following (`out.txt`):

- |G| = 2304, and P is a Sylow 2-subgroup.
- P is special, with Z(P) = P' = Φ(P) elementary abelian of order 4.
- Some noncentral x ∈ P has |x^P| = 2.
- None of the 7 quotients of U(8), the Sylow 2-subgroup of PSU(3,8), by a normal subgroup of order 2 is isomorphic to P. The same holds for all index-256 quotients for n ≤ 3. For n ≥ 4, any nonabelian quotient Q has |Q:Q'| = 2^{2n} > 64 = |P:P'| by the note's Lemma 3.1, whose proof I read.
- For F = LF(f), with f(2) = abelian groups of exponent dividing 3 and f(odd) = all groups, G is not in F, but all 538 classes of proper subgroups are in F, and the F-residual of G is P. Membership is tested on 2-chief factors via their centralizer quotients.

Not checked: the note's claim that 2304 is the least order of a counterexample (its Theorem 5.4).
