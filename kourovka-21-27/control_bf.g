# Cross-check with Burness-Fusari (arXiv:2409.01043v2), Remark 6(e): G = L2(7), H = S4.
# Delta(G) = C u D (the two classes of elements of order 7), C^2 = D^2 = {x : |x| <> 1, 4},
# CD = {x : |x| <> 2}.
tbl := CharacterTable("L3(2)"); r := NrConjugacyClasses(tbl); ord := OrdersClassRepresentatives(tbl);
S4 := First(Maxes(tbl), m -> Size(CharacterTable(m)) = 24);
D := Difference([1..r], Set(GetFusionMap(CharacterTable(S4), tbl)));
Prod := function(i, j) return Filtered([1..r], k -> ClassMultiplicationCoefficient(tbl, i, j, k) <> 0); end;
Print("derangement classes: ", ClassNames(tbl){D}, "\n");
Print("C^2 orders: ", Set(ord{Prod(D[1], D[1])}), "  D^2 orders: ", Set(ord{Prod(D[2], D[2])}), "  CD orders: ", Set(ord{Prod(D[1], D[2])}), "\n");
QUIT;
