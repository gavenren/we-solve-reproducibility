# Kourovka 21.27 via maximal subgroups, using only the Character Table Library.
# If H <= M then the classes meeting H are among those meeting M, so D_M is contained in D_H
# and D_M^2 = G implies D_H^2 = G. Hence it suffices to treat the primitive actions G/M,
# M maximal. For each simple table with stored maxes, D_M = classes not met by the fusion of M.
names := AllCharacterTableNames(IsSimple, true, IsAbelian, false, IsDuplicateTable, false);
ntab := 0; nmax := 0; nbad := 0; skipped := [];
for nm in names do
  tbl := CharacterTable(nm);
  if HasMaxes(tbl) and Size(tbl) <= 10^25 then
    r := NrConjugacyClasses(tbl);
    ok := true; fus := [];
    for m in Maxes(tbl) do
      f := GetFusionMap(CharacterTable(m), tbl);
      if f = fail then ok := false; break; fi;
      Add(fus, Set(f));
    od;
    if not ok then Add(skipped, nm); continue; fi;
    ntab := ntab + 1;
    Mcache := [];
    for meet in fus do
      nmax := nmax + 1;
      D := Difference([1..r], meet);
      covered := [];
      for i in D do for j in D do
        if not IsBound(Mcache[(i-1)*r+j]) then
          Mcache[(i-1)*r+j] := Filtered([1..r], k -> ClassMultiplicationCoefficient(tbl, i, j, k) <> 0);
        fi;
        UniteSet(covered, Mcache[(i-1)*r+j]);
        if Length(covered) = r then break; fi;
      od; if Length(covered) = r then break; fi; od;
      if Length(covered) < r then nbad := nbad + 1; Print("COUNTEREXAMPLE ", nm, " max of order ", Size(tbl)/r, "\n"); fi;
    od;
    Print(nm, " (order ", Size(tbl), "): ", Length(fus), " maximal classes ok\n");
  else
    Add(skipped, nm);
  fi;
od;
Print("DONE tables=", ntab, " primitive actions=", nmax, " counterexamples=", nbad, "\n");
Print("SKIPPED (no maxes or fusions stored): ", Length(skipped), "\n");
QUIT;
