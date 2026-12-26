# Kourovka 15.96(a): explicit instances of Jiang Yang's construction (arXiv:2611.38799)

`check.g` (GAP 4.12, about 1 min) builds B = ⟨τ1, f⟩ ≤ T wr (Z/16 ⋊ ⟨x↦−x⟩) as permutations on 16·|T| points, using the paper's p=2, m=4 recipe: s(x)=1−x, f(0)=v of order 4, f=1 on {±1}, {±2}, generators of T on further pairs {±x}. It sets t = f·s and α = conjugation by t.

| T | dl(T) | \|B\| | d(B) | dl(B) | exp(B') | \|α\| | (gt)^8=1 |
|---|---|---|---|---|---|---|---|
| C4 | 1 | 2^36 | 2 | 2 | 4 | 8 | yes (3000 random g) |
| Q8×C4 | 2 | 2^47 | 2 | 3 | 4 | 8 | yes |
| SmallGroup(32,·), exp 4, dl 2 | 2 | 2^51 | 2 | 3 | 4 | 8 | yes |

The identity (gt)^8 = g·α(g)···α^7(g)·t^8, together with t^8=1, makes α a splitting automorphism of order 8 once (gt)^8=1 for all g. The paper proves this for all g; here it is sampled.

Unbounded derived length needs exponent-4 groups T of every derived length, which comes from Razmyslov's theorem. `find_dl3.g` confirms that no group of exponent 4 and order ≤ 2^8 has derived length 3, so the dl(B)=4 case was not built.
