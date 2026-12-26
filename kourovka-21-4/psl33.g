# Exhaustive check: in PSL(3,3) acting via the two parabolic classes (points/lines, order 432),
# which 4-multisets of these classes admit a regular orbit (trivial intersection of conjugates)?
G := Image(SmallerDegreePermutationRepresentation(PSL(3,3)));
cls := Filtered(List(ConjugacyClassesSubgroups(G), Representative), H -> Size(H) = 432);
Print("classes of order 432: ", Length(cls), "\n");
Exact := function(Hs)
  local tr, rec2, I2, I3, a, b, c;
  tr := List(Hs, H -> RightTransversal(G, H));
  for a in tr[2] do
    I2 := Intersection(Hs[1], Hs[2]^a);
    for b in tr[3] do
      I3 := Intersection(I2, Hs[3]^b);
      for c in tr[4] do
        if Size(Intersection(I3, Hs[4]^c)) = 1 then return true; fi;
      od;
    od;
  od;
  return false;
end;
for t in UnorderedTuples([1..Length(cls)], 4) do
  Print(t, " regular: ", Exact(cls{t}), "\n");
od;
QUIT;
