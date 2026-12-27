# Kourovka 21.27: products of two derangements in simple transitive groups

- `check.g`: for every nonabelian simple group G of order <= 10^6 (GAP's SimpleGroupsIterator,
  56 groups) and every conjugacy class of proper subgroups H (one per equivalence class of
  transitive actions, 3113 actions in all), D = union of classes of G not meeting H. Then
  DD = G iff every class k has classes i, j in D with nonzero class multiplication coefficient.
  Output `check_out.txt`: no counterexample.
- `control.g` / `control_out.txt`: brute-force products of derangements agree with the class
  test for A5 on 5, 6, 10 points and PSL(2,7) on 7, 8 points; for S3 on 3 points (not simple)
  both report DD <> G, so the test can fail.
