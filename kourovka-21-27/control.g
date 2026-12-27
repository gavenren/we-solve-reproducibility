# Controls. (1) BruteTest force: for A5 on 5, 6, 10 points and PSL(2,7) on 7, 8 points, compute DD directly.
# (2) The class-coefficient test must detect a failure: S3 on 3 points (not simple) has DD <> G.
ClassTest := function(G, H)  # class-coefficient version, as in check.g
  local tbl, r, meet, D, covered;
  tbl := CharacterTable(G); r := NrConjugacyClasses(tbl);
  meet := Set(FusionConjugacyClasses(H, G)); D := Difference([1..r], meet);
  covered := Union(List(D, i -> Union(List(D, j -> Filtered([1..r], k -> ClassMultiplicationCoefficient(tbl, i, j, k) <> 0)))));
  return Length(covered) = r;
end;
BruteTest := function(P)  # P a transitive permutation group
  local D;
  D := Filtered(AsList(P), g -> NrMovedPoints(g) = NrMovedPoints(P));
  return Size(Set(Concatenation(List(D, a -> List(D, b -> a*b))))) = Size(P);
end;
for x in [[AlternatingGroup(5), 5], [AlternatingGroup(5), 6], [AlternatingGroup(5), 10], [PSL(2,7), 7], [PSL(2,7), 8]] do
  P := Action(x[1], RightCosets(x[1], First(List(ConjugacyClassesSubgroups(x[1]), Representative), H -> Index(x[1], H) = x[2])), OnRight);
  Print("degree ", x[2], " order ", Size(P), ": brute force ", BruteTest(P), ", class test ", ClassTest(P, Stabilizer(P, 1)), "\n");
od;
S := SymmetricGroup(3);
Print("S3 on 3 points: brute force ", BruteTest(S), ", class test ", ClassTest(S, Stabilizer(S, 1)), "\n");
QUIT;
