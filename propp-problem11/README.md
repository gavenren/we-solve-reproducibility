# Propp Problem 11: intruded 2n x 2n squares

T(n,m) = number of domino tilings of the 2n x 2n square with the m horizontal dominoes (k,k),(k,k+1), k=0..m-1, removed (row 0 at the bottom; this is the picture in Propp's 1999/2015 text, with m = n/2 there).

- `kd.c`, `kdc.py`, `kdet.py`: exact counts as |det| of a Kasteleyn matrix mod many primes p = 1 mod 4, recombined by CRT (enough primes for Bregman's bound). Build: `gcc -O2 -o kd kd.c`.
- `intr3.py a b`: computes T(n,m) for a <= n < b, 0 <= m <= n+2 into `data/`.
- `propp_values.py`: reproduces Propp's printed factorizations (n = 2..10, m = n/2) and Pachter's single tiling (n = m = 8).
- `kast_check.py`: m = 0 agrees with Kasteleyn's product formula (n <= 20).
- `intr_check.py`: tests T = 2^(n-m) x odd square, the zeros for m > n, the mod-4 rule and 2-adic periodicity.
- `out.txt`: output of the three scripts.
