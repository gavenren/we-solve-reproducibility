# Elliptic billiard invariants k117 and k118

`check.py` (mpmath, 40 digits) builds N-periodic billiard orbits in the ellipse a=1.5, b=1 with a
confocal elliptic caustic found by bisection on the rotation number, and evaluates, over six
starting points, the sums and products of the caustic-split side lengths l_i=|P_i''-P_i| and
r_i=|P_{i+1}-P_i''|. `out.txt`: for odd N, sum l = sum r = L/2 to ~1e-38 (k118); for even N,
prod l and prod r are constant to ~1e-38 (k117). Controls: prod l varies for odd N, sum l varies
for even N. Proofs: Stachel, arXiv:2105.03362 Thm 4.5 (k118), arXiv:2105.03624 Thm 10 (k117).
