# Kourovka 21.27: in every faithful transitive action of a finite nonabelian simple group G,
# is every element a product of two derangements?
# A transitive action is the action on cosets of a proper subgroup H (faithful as G is simple);
# g is a derangement iff its class does not meet H. D is a union of classes, so
# DD = G iff every class k has classes i, j in D with class multiplication coefficient a_ijk > 0.
maxord := Int(ARGV_MAX);
it := SimpleGroupsIterator(60, maxord);
ngroups := 0; nactions := 0; nbad := 0;
for G in it do
  ngroups := ngroups + 1;
  tbl := CharacterTable(G); cc := ConjugacyClasses(tbl); r := Length(cc);
  M := List([1..r], i -> List([1..r], j -> Filtered([1..r], k -> ClassMultiplicationCoefficient(tbl, i, j, k) <> 0)));
  subs := Filtered(List(ConjugacyClassesSubgroups(G), Representative), H -> Size(H) < Size(G));
  minfrac := 1;
  for H in subs do
    nactions := nactions + 1;
    meet := Set(FusionConjugacyClasses(H, G));
    D := Difference([1..r], meet);
    covered := Union(List(D, i -> Union(List(D, j -> M[i][j]))));
    if Length(covered) < r then
      nbad := nbad + 1;
      Print("COUNTEREXAMPLE ", G, " |H|=", Size(H), " missing classes ", Difference([1..r], covered), "\n");
    fi;
  od;
  Print(Size(G), " ", ClassNames(tbl)[r], " ok: ", Length(subs), " transitive actions (one per class of proper subgroups)\n");
od;
Print("DONE simple groups of order <= ", maxord, ": groups=", ngroups, " actions=", nactions, " counterexamples=", nbad, "\n");
QUIT;
