# Tight Hamilton decompositions of small complete hypergraphs

`search.py` looks for decompositions of the complete k-uniform hypergraph K_n^(k) into tight Hamilton cycles, for small (n, k) with n | C(n,k). It uses Algorithm X exact cover over all tight Hamilton cycles (vertex 0 fixed, reversal identified). Each decomposition found is re-checked independently: the edges must cover every k-set exactly once.

`out.txt` lists explicit decompositions for (n,k) = (7,3), (8,3), (7,4), (8,5) and (10,3). The (10,3) case takes about 25 s.

These are small sanity cases of the Frankl / Bailey–Stevens circle conjecture. They are not a check of Bahmanian's asymptotic proof (arXiv:2612.40604), which covers only sufficiently large n.
