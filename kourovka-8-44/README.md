# Kourovka 8.44 (Mennicke groups G_p)

- `gap -q -o 12g check.g < /dev/null` (a few minutes; output in `out.txt`). Computes |G_p| = 60, 1092, 2448 for p = 5, 13, 17.
  Gets the same orders for PSL2(Z[i])/Q_I from Fine's presentation plus t^p and t^r u. For p = 29 (r = 12), shows that
  the kernel of G_29 -> PSL(2,29) has index 12180 and 28 infinite cyclic factors in its abelianization.
- `python3 relator.py` (sympy): T_{-i} S T_{2i} S has trace 0, so Mennicke's last relator dies in PSL2(Z[i])/Q_I.
- `python3 primes.py` (sympy): the admissible primes up to 10^5 not covered by Görner's Theorem 8.2
  (arXiv:1406.2827) are exactly 2, 5, 13, 17, 29.
