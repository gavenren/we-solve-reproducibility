# Reproduces the five factored values printed by Propp (1999, Problem 11) for m = n/2.
from kdc import count_c
from intr3 import region
import sympy as sp
for n in (2,4,6,8,10): print(n, n//2, sp.factorint(count_c(region(n,n//2))))
print("n=8, m=8 (Pachter's forced region):", count_c(region(8,8)))
