# Triangle-free graphs with 3·δ(G) ≥ n

`check.py N` enumerates, for each n ≤ N, all triangle-free graphs on n vertices with
minimum degree ≥ ⌈n/3⌉ (nauty-geng -t -d⌈n/3⌉) and computes each chromatic number exactly
by backtracking. `output.txt` covers n ≤ 17 (the n = 18 run was stopped).

Result: maximum chromatic number ≤ 4 for every n ≤ 17, and 4 is attained at n = 12 and n = 15.
At n = 12, δ = 4 = n/3 exactly, two graphs are 4-chromatic; one is the 4-regular Chvátal graph
(`example.py`), so the bound 4 is attained on the boundary 3δ = n.

This is a sanity check of Li–Li, arXiv:2609.24097, Theorem (δ ≥ n/3 ⇒ 4-colourable), not a proof.
