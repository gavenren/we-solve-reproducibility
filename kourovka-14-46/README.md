# Kourovka 14.46: rebuilding the PΓL(2,32) line-transitive 2-(496,4,1) design

`check.g` (GAP 4.12, a few minutes):
- Takes G = PΓL(2,32) acting on the 496 cosets of its unique class of index-496 subgroups (C3:(C11:C10), the normaliser of a nonsplit torus).
- For each class of subgroups H of order 8 (the line-stabiliser order 163680/20460), enumerates the H-invariant 4-sets, keeps those whose full set-stabiliser has order 8, and tests whether the G-orbit is a 2-(496,4,1) design (20460 lines covering all 122760 pairs).

Result: four such base lines are found, each giving a linear space with G line- and point-transitive and line stabiliser C2^3. PSL(2,32) has exactly 5 orbits on the lines, as Zhang (arXiv:2612.27991, Thm 1.1) and Alavi–Daneshkhah–Liebeck–Praeger state. The four were not tested for isomorphism.
