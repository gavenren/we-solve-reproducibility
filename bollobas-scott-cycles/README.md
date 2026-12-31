# Bollobás–Scott weighted cycle question (AIM Caccetta–Häggkvist report, Conj. 6.23)

Record: prb_fbfbee842918431aa2cf219351d3829e (UnsolvedMath 20001068). The record's aid reports a 26-vertex
counterexample to the unqualified wording but gives no data. This folder gives an explicit, exactly verified
14-vertex counterexample built by the aid's one-way reverse gluing.

- `local_search.py n seed steps`: heuristic search over arc supports; for each support, a cutting-plane LP
  maximises the minimum weighted outdegree subject to every simple cycle having weight <= 1.
  Used only to FIND the 7-vertex support; nothing below depends on it.
- `find_and_verify.py` (output `find_and_verify_out.txt`): LP over the found support (s* = 21/20), rational weights,
  exhaustive enumeration of all 56 simple cycles of H with Fractions; scale by 40/41; glue H, reversed H and weight-1
  arcs x' -> x; exhaustive enumeration of all simple cycles of the 14-vertex graph. Control: K_4^* has 20 simple cycles.
- `independent_check.py` (output `independent_check_out.txt`): independent re-check with networkx.simple_cycles,
  listing all 41 positive-weight arcs with exact weights.

Result: min weighted in- and outdegree 42/41, every simple directed cycle has weight exactly 40/41. Not strongly connected
(the strongly connected version is not addressed).

Note: an earlier scratch LP over the complete digraph (not committed) reported s*(n) = (n-1)/n; that was a bug in its
pruned cycle separation (the 7-vertex H here shows s*(7) >= 21/20). It is not used.
