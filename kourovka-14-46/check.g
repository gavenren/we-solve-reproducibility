# Find a line-transitive 2-(496,4,1) design admitting PGammaL(2,32) (Zhang, arXiv:2612.27991).
G := PGammaL(2,32);;  Print("|G| = ", Size(G), "\n");
cands := Filtered(List(ConjugacyClassesSubgroups(G), Representative), H -> Index(G,H) = 496);;
Print("subgroup classes of index 496: ", Length(cands), " with structures ", List(cands, StructureDescription), "\n");
found := [];
for P in cands do
  act := Action(G, RightCosets(G, P), OnRight);;
  Print("point action transitive of degree ", NrMovedPoints(act), "\n");
  # line stabilisers have order |G|/20460 = 8
  for H in List(Filtered(ConjugacyClassesSubgroups(act), c -> Size(Representative(c)) = 8), Representative) do
    orbs := Orbits(H, [1..496]);
    # H-invariant 4-sets = unions of H-orbits with total size 4
    small := Filtered(orbs, o -> Length(o) <= 4);
    combos := [];
    for o4 in Filtered(small, o -> Length(o) = 4) do Add(combos, [o4]); od;
    o2 := Filtered(small, o -> Length(o) = 2); o1 := Filtered(small, o -> Length(o) = 1);
    for c in Combinations(o2, 2) do Add(combos, c); od;
    for a in o2 do for c in Combinations(o1, 2) do Add(combos, Concatenation([a], c)); od; od;
    if Length(o1) <= 30 then for c in Combinations(o1, 4) do Add(combos, c); od; else Print("    (skipping 4 fixed points: ", Length(o1), " fixed points)\n"); fi;
    Print("    H=", StructureDescription(H), " orbit lengths<=4: ", Collected(List(small, Length)), " candidate 4-sets: ", Length(combos), "\n");
    for combo in combos do
      if true then
        L := Set(Concatenation(combo));
        if Size(Stabilizer(act, L, OnSets)) <> 8 then continue; fi;
        lines := Orbit(act, L, OnSets);
        if Length(lines) = 20460 then
          pairs := Set(Concatenation(List(lines, l -> Combinations(l, 2))));
          if Length(pairs) = 496*495/2 then
            Add(found, [StructureDescription(H), L]);
            Print("  LINEAR SPACE: 2-(496,4,1) design, 20460 lines, line stabiliser ", StructureDescription(Stabilizer(act, L, OnSets)),
                  ", G line-transitive and point-transitive; number of PSL(2,32)-orbits on lines: ",
                  Length(Orbits(Image(ActionHomomorphism(G, RightCosets(G,P), OnRight), DerivedSubgroup(G)), lines, OnSets)), "\n");
          fi;
        fi;
      fi;
    od;
  od;
od;
Print("designs found (up to the choices above): ", Length(found), "\n");
QUIT;
