# Kourovka 17.39: checks for Gong–Lu–Yang–Zeng, arXiv:2609.22764

Kourovka Problem 17.39 (Vasil'ev–Shemetkov) asks whether there is an n such that, in every finite
soluble group, the hypercentre is the intersection of n system normalizers.
T. Gong, Y. Lu, Y. Yang and M. R. Zeng (arXiv:2609.22764, Sept 2026) answer no. Their group is
G_{m,q} = V ⋊ (U × ⟨t⟩), where V = F_q^{m+1}, U is the group of shears (x,z) ↦ (x, z + b·x), and t = −1.

`check.g` builds G_{m,q} as an affine matrix group over GF(q) and converts it to a pc group. It
then computes in GAP, independently of the paper's arguments:
- |G| and the derived length;
- the hypercentre and the Frattini subgroup;
- all system normalizers. These come from GAP's `SylowSystem`, with the Hall p'-subgroups formed
  from the other Sylow members, and all conjugates are taken. They are cross-checked against
  {N_G(T) : |T| = 2};
- the least number of system normalizers whose intersection equals the hypercentre, by exhaustive
  search (the first member is fixed using conjugacy);
- the same quantities for G/Φ(G).

Results (`out.txt`) for (m,q) = (1,3), (2,3), (3,3), (1,5), (2,5), (1,7), (1,9) all agree with
Theorem A:
- |G| = 2q^{2m+1}, metabelian, Z_∞ = 1, |Φ| = q;
- there are q^{m+1} system normalizers;
- the least number needed is m+1;
- for G/Φ(G) the least number is 2.

The paper's proof (6 pp.) was also read line by line; it is elementary and I found no gap.
