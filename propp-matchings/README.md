# Checks for Propp's "Twenty open problems in enumeration of matchings" (math/9801060)

Standard-library Python 3. `pm.py` counts perfect matchings exactly with a frontier dynamic programme
(no determinants or sign conventions, so holes are handled correctly). Regions are built as Propp's
vaxmaple-style A/V (lozenge) pictures or as sets of square cells (dominoes).

| script | what it does | output |
|---|---|---|
| `checks.py 5` | Problems 1-4: central-lozenge fraction, punctured hexagons, three-dent hexagons, holey hexagons | `checks_out.txt` |
| `formulas.py` | compares exact counts with Okada-Krattenthaler Thm 1 (P2), Eisenkolbl Cor. 2 (P3), Eisenkolbl Thms 1-2 (P4 opposite case), Helfgott-Gessel Sec. 6 (P10) | `formulas_out.txt` |
| `aztec.py` | Aztec rectangle / diamond helpers (cells (i,j) with abs(i+j)<=r1, abs(i-j)<=r2) | |
| `p8.py 10` | Problem 8: Aztec diamond minus (0,0) and (-1,-2); reproduces Propp's table incl. 2^24*3^2*73 at n=8 | `p8_out.txt` |

Problem 9 (2n x (2n+1) Aztec rectangle minus the centre) gives 8, 2304, 7372800, 513802240000,
464049741496320000 for n=1..5, equal to Ciucu's Theorem 4.1 (as restated by Krattenthaler, math/9712204,
Thm 7) with m=n, N=2n and the middle vertex t=n+1 removed; see `p9.py`.
Apache-2.0.
