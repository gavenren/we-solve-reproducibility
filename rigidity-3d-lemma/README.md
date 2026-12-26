# Generic 3D rigidity in deterministic polynomial time: checks for arXiv:2612.38174 Lemma 2.2

`check.py` (sympy) verifies the finite computations in van Dobben de Bruyn–Tyomkyn's Lemma 2.2:
1. B_S T = 0 using only commutation between different variable classes. Each class is modelled with noncommutative symbols, with cross-class factors reordered.
2. ψ(T) has rank 6, and rows 7,8,9,2,3,6 are lower triangular with determinant −1.
3. K5 is a circuit of the generic 3D rigidity matroid: rank 9 at a random rational point, and every 9 rows are independent.

The three cited theorems (Klep–Vinnikov–Volčič; Jackson–Tanigawa 2612.32313; Arvind–Chatterjee–Mukhopadhyay 2404.07986) are not checked here.
