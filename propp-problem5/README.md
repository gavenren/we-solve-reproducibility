# Propp Problem 5: Carlitz cokernels, independent check

`snf.py N` compares, for all 1 <= a,b,c <= N:
- the invariant factors (entries != 1) of the Smith normal form over Z of the b x b Carlitz matrix C[i,j] = binom(a+c, a+i-j), computed directly with SymPy; and
- the prediction obtained by setting q = 1 in the Smith form over Z[q,q^-1] claimed by W. Chen (Hexagon preprint 2612.03408, Dec 2026): the cyclotomic factor Phi_m with multiplicity r_m in MacMahon's product occurs once in each of the last r_m diagonal entries, so the t-th nontrivial invariant factor is the product of Phi_m(1) over m with r_m >= t (Phi_m(1) = p if m is a power of the prime p, else 1).

`out.txt`: N = 16 (4096 triples), 0 mismatches; also Kuperberg's example a=b=c=2 gives Z/2 x Z/10.
