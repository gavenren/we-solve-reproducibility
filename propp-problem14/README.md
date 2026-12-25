# Propp Problem 14: Aztec window polynomials for widths up to 26

T(x,w) = number of domino tilings of D_{x+w} minus D_x, D_n = cells (i,j) with |i+1/2|+|j+1/2| <= n.

- `kd.c` + `kdc.py`: exact count as |det| of a Kasteleyn matrix (weights 1 horizontal, sqrt(-1) vertical), computed modulo many primes p = 1 mod 4 and recombined by CRT. The number of primes covers Bregman's bound 24^(n/4).
- `az.py`: independent broken-profile transfer-matrix count (slow); `crosscheck.py` compares the two and checks Aztec diamonds and Ciucu's AD18\AD3 value.
- `runc.py w N`: writes T(x,w) for x = 0..N-1 to `data/kvals_w{w}.txt` (build first: `gcc -O2 -o kd kd.c`).
- `fit2.py`: takes the exact square / fourth root of T (after dividing by c = 1, 2 or 1/2), interpolates it as a polynomial M in u = (x+w/4)^2 from the first deg+1 points, and checks every remaining point exactly. Also tests the conjectured degree and leading coefficient. Results in `data/M_w{w}.txt`.
- `irr.py`: irreducibility over Q and functional indecomposability of each M.
- `out.txt`: output of fit2.py, irr.py, crosscheck.py.
