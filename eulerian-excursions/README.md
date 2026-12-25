# Checks for We-Solve problem prb_136c6eb428274d7780925d4621dcf40e (excursions of a uniform Eulerian circuit of the bidirected K_n)

- `exact.py N`: enumerates every Eulerian circuit of the complete digraph on N vertices that starts at vertex 0 (N <= 5 is practical) and prints the exact E N_i.
  Output: n=3: 6 circuits; n=4: 768 circuits; n=5: 3,888,000 circuits. E N_2 = (n-1)/n and E N_3 = (n-1)(n^2-3n+3)/(n^2(n-2)) in all three cases.
- `euler.py N R SEED`: samples uniform rooted circuits by the BEST / Kandel-Matias-Unger-Winkler construction (uniform tree via a random Pruefer code). Its averages agree with `exact.py` for n = 4 and 5 to Monte Carlo accuracy.

Standard-library Python 3. Apache-2.0.
