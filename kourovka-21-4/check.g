# Independent small-case check of Kourovka 21.4 / 17.41 (Yang–Yang–Zhong, arXiv:2612.39620).
# For almost simple G (socle T), find the maximal solvable subgroups up to conjugacy
# (it suffices to treat those: a regular tuple stays regular on passing to subgroups),
# and for every multiset of 5 such classes find g2..g5 in T with H1 ∩ H2^g2 ∩ ... = 1.
# Also report the 4-subgroup failures (to see sharpness).
MaxSolvableClasses := function(G)
  local cls, sol, max, c, H, isMax;
  cls := ConjugacyClassesSubgroups(LatticeByCyclicExtension(G, IsSolvableGroup));
  sol := List(cls, Representative);
  max := [];
  for H in sol do
    isMax := ForAll(sol, K -> Size(K) <= Size(H) or
             ForAll(ConjugateSubgroups(G, K), L -> not IsSubgroup(L, H)));
    if isMax then Add(max, H); fi;
  od;
  return max;
end;
FindRegular := function(T, Hs, tries)
  local t, gs, I, i;
  for t in [1..tries] do
    I := Hs[1];
    for i in [2..Length(Hs)] do
      I := Intersection(I, Hs[i]^PseudoRandom(T));
      if Size(I) = 1 then break; fi;
    od;
    if Size(I) = 1 then return true; fi;
  od;
  return false;
end;
Check := function(name, G)
  local T, M, k, combos, c, ok, bad4, res;
  T := Socle(G);
  M := MaxSolvableClasses(G);
  ok := true;
  for c in UnorderedTuples([1..Length(M)], 5) do
    if not FindRegular(T, M{c}, 400) then ok := false; Print("  FAIL5 ", name, " ", List(M{c}, Size), "\n"); fi;
  od;
  bad4 := Filtered(UnorderedTuples([1..Length(M)], 4), c -> not FindRegular(T, M{c}, 400));
  Print(name, " |G|=", Size(G), " maximal solvable classes: ", List(M, Size),
        "  all 5-tuples regular (g_i in socle): ", ok,
        "  4-tuples with no regular orbit found: ", List(bad4, c -> List(M{c}, Size)), "\n");
end;
groups := [
 ["A5", AlternatingGroup(5)], ["S5", SymmetricGroup(5)],
 ["PSL(2,7)", PSL(2,7)], ["PGL(2,7)", PGL(2,7)],
 ["A6", AlternatingGroup(6)], ["S6", SymmetricGroup(6)],
 ["PSL(2,8)", PSL(2,8)], ["PGammaL(2,8)", PGammaL(2,8)],
 ["PSL(2,11)", PSL(2,11)], ["PGL(2,11)", PGL(2,11)],
 ["PSL(2,13)", PSL(2,13)], ["PGL(2,13)", PGL(2,13)],
 ["PSL(2,17)", PSL(2,17)], ["A7", AlternatingGroup(7)], ["S7", SymmetricGroup(7)],
 ["PSL(2,19)", PSL(2,19)], ["PSL(2,16)", PSL(2,16)],
 ["PSL(3,3)", PSL(3,3)], ["PSU(3,3)", PSU(3,3)], ["PSL(2,23)", PSL(2,23)],
 ["PSL(2,25)", PSL(2,25)], ["M11", MathieuGroup(11)], ["PSL(2,27)", PSL(2,27)],
 ["A8", AlternatingGroup(8)], ["S8", SymmetricGroup(8)], ["PSL(3,4)", PSL(3,4)] ];
for g in groups do Check(g[1], Image(SmallerDegreePermutationRepresentation(g[2]))); od;
QUIT;
