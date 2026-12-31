# Small-case checks: antidirected trees, oriented trees in eulerian digraphs, long paths/cycles in eulerian digraphs

`check.c` enumerates all labelled digraphs (no loops, no repeated arcs, opposite arcs allowed) on n vertices and checks:

- (A) every digraph with |A| > (k-2)|V| contains every antidirected tree on k vertices
  (Addario-Berry–Havet–Linhares Sales–Reed–Thomassé conjecture; proved by Riordan–Scott arXiv:2609.15893 Thm 4 / Conj. 3,
  and independently Santos–Stein–Williams arXiv:2609.09142);
- (B) every eulerian digraph (indegree = outdegree at each vertex) with |A| > (k-2)|V| contains every oriented tree on k vertices
  (Mubayi–Verstraete arXiv:2609.10987; Riordan–Scott Thm 5);
- (C) every eulerian digraph with m arcs has a directed path with at least ceil(m/n) arcs (consequence of (B)), and the
  minimum over eulerian digraphs of (longest cycle length)/(m/n) (cf. Bai–Wu arXiv:2612.21974 Cor. 1.5 with unit weights).

Trees are generated as all labelled recursive trees with both orientations of each edge (all oriented trees up to isomorphism
appear). Containment = injective arc-preserving map, by backtracking.

Results (`check_out.txt`, n = 1..5, all digraphs; `check6_eul_out.txt`, n = 6, eulerian digraphs only, 1m30s):
- no violation of (A) for n <= 5 (12.9M containment checks at n = 5);
- no violation of (B) or (C) for n <= 6 (1,375,952 eulerian digraphs at n = 6);
- min longest-cycle/(m/n) = n/(n-1) for n = 2..6 (at m = 2n-2).
- negative control (all digraphs, n <= 5): 20 digraphs with m > n miss the non-antidirected directed path 0->1->2, so
  the antidirected hypothesis in (A) is needed and the search does detect missing trees. (At n = 6 in eulerian-only mode
  this control is not meaningful and reads 0.)
Small cases only; this is a sanity check of the published statements, not a proof.
