# Erdős #587: checks for Chen, arXiv:2612.28998

`check.py` (run as `python3 check.py 6000`; output in `out.txt`, about 10 minutes) checks three things.

1. For every q ≤ 6000 and every b coprime to q, let L(b,q) be the least n ≥ 1 such that bn is a square mod q. The script confirms 21·L(b,q)² ≤ 80q. Equality holds only at q = 1680, and only for b in the square class of −1. This is Lemma 19 restricted to q ≤ 6000; the paper checks it by computer up to 10⁶ and proves it beyond that.
2. L(−1,1680) = 80, so the constant is 80²/1680 = 80/21.
3. Chen's lower-bound construction A = {d(1680·d·i − 1) : 1 ≤ i < 80d} for d = 2 and d = 3 (159 and 239 elements). An exact subset-sum bitset shows that no nonempty subset sums to a square. Here |A|³/max A is 3.762 and 3.778, tending to 80/21 ≈ 3.8095.

The script does not check the upper bound (the long, computer-assisted Sections 3–4).
