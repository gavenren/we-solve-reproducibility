# Idoneal numbers: finite check

`check.py N` lists every n ≤ N that is not of the form ab + bc + ca with 0 < a < b < c. That is Euler's criterion for idoneal numbers. It uses numpy and takes about 40 s for N = 10^7.

For n ≤ 5000 it cross-checks the list against the class-group criterion: every reduced primitive form of discriminant −4n is ambiguous.

Result (`out.txt`): up to 10^7 there are exactly the 65 classical idoneal numbers, the largest being 1848. This is only a finite search. Completeness of the list follows from Weinberger (1973) under GRH.
