# Brute-force check of Kourovka 17.112 (a),(b) on small simple groups, against
# S. Zhang, arXiv:2610.12329 (Thm 1.1: proper nontrivial ordinary G-permutable subgroups exist iff
# G = PSL2(q) (q>=4, q !≡ 3 mod 4), Sz(2^(2a+1)), J1, Sp4(4), PSp4(p) with p ≡ 1,13,17 mod 24)
# and arXiv:2610.12295 (no simple group has a proper nontrivial hereditarily G-permutable subgroup).
PermutesWithSomeConjugate := function(G, A, B, NB)
  local dc, x, Bx;
  for dc in DoubleCosets(G, NB, A) do
    x := Representative(dc); Bx := B^x;
    if Size(ClosureGroup(A, Bx)) * Size(Intersection(A, Bx)) = Size(A) * Size(B) then return true; fi;
  od;
  return false;
end;
IsGPermutable := function(G, A, reps, norms)
  local i;
  for i in [1..Length(reps)] do
    if not PermutesWithSomeConjugate(G, A, reps[i], norms[i]) then return false; fi;
  od;
  return true;
end;
SubReps := function(G)
  return List(ConjugacyClassesSubgroups(G), Representative);
end;
IsHereditarily := function(G, A)
  local E, reps, norms;
  for E in IntermediateSubgroups(G, A).subgroups do
    reps := SubReps(E); norms := List(reps, B -> Normalizer(E, B));
    if not IsGPermutable(E, A, reps, norms) then return false; fi;
  od;
  return true;
end;
Check := function(name, G, predicted)
  local reps, norms, perm, A, her;
  reps := SubReps(G); SortBy(reps, Size);
  norms := List(reps, B -> Normalizer(G, B));
  perm := Filtered(reps, A -> Size(A) > 1 and Size(A) < Size(G) and IsGPermutable(G, A, reps, norms));
  her := Filtered(perm, A -> IsHereditarily(G, A));
  Print(name, " |G|=", Size(G), ": proper nontrivial G-permutable classes (orders) ", List(perm, Size),
        "; predicted exists=", predicted, ", observed exists=", perm <> [],
        "; hereditarily G-permutable among them: ", List(her, Size), "\n");
end;
L := [ ["PSL(2,4)=A5", PSL(2,4), true], ["PSL(2,7)", PSL(2,7), false], ["PSL(2,9)=A6", PSL(2,9), true],
  ["PSL(2,8)", PSL(2,8), true], ["PSL(2,11)", PSL(2,11), false], ["PSL(2,13)", PSL(2,13), true],
  ["PSL(2,17)", PSL(2,17), true], ["A7", AlternatingGroup(7), false], ["PSL(2,19)", PSL(2,19), false],
  ["PSL(2,16)", PSL(2,16), true], ["PSL(3,3)", PSL(3,3), false], ["PSU(3,3)", PSU(3,3), false],
  ["PSL(2,23)", PSL(2,23), false], ["PSL(2,25)", PSL(2,25), true], ["M11", MathieuGroup(11), false],
  ["PSL(2,27)", PSL(2,27), false], ["PSL(2,29)", PSL(2,29), true], ["PSL(2,31)", PSL(2,31), false],
  ["A8", AlternatingGroup(8), false], ["PSL(3,4)", PSL(3,4), false], ["PSL(2,37)", PSL(2,37), true],
  ["PSU(4,2)", PSU(4,2), false], ["Sz(8)", SuzukiGroup(IsPermGroup, 8), true], ["PSL(2,32)", PSL(2,32), true] ];
for g in L do Check(g[1], Image(SmallerDegreePermutationRepresentation(g[2])), g[3]); od;
QUIT;
