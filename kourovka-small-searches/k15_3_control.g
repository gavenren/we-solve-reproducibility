# Control: the same test finds Isaacs's non-solvable example SL(2,5) (two faithful characters of degree 2
# whose product is irreducible of degree 4) and nothing in the solvable SL(2,3).
for G in [SL(2,5), SL(2,3)] do
  F := Filtered(Irr(G), x -> x[1] > 1 and Size(KernelOfCharacter(x)) = 1);
  Print(StructureDescription(G), ": ", Filtered(Cartesian([1..Length(F)], [1..Length(F)]), ab -> ab[1] <= ab[2] and ScalarProduct(F[ab[1]]*F[ab[2]], F[ab[1]]*F[ab[2]]) = 1), " pairs among faithful degrees ", List(F, x -> x[1]), "\n");
od;
QUIT;
