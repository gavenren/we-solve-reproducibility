# Kourovka 18.56: finite 2-group G, |G|>2, with [H:H_G] <= 2 for all H; is there an abelian A with [G:A] = 4?
maxe := Int(ARGV_E);
nsat := 0;
for e in [2..maxe] do
  for G in AllSmallGroups(2^e) do
    ok := ForAll(ConjugacyClassesSubgroups(G), c -> Index(Representative(c), Core(G, Representative(c))) <= 2);
    if ok then
      nsat := nsat + 1;
      has := ForAny(ConjugacyClassesSubgroups(G), c -> Index(G, Representative(c)) = 4 and IsAbelian(Representative(c)));
      if not has then Print("COUNTEREXAMPLE ", IdGroup(G), "\n"); fi;
    fi;
  od;
  Print("order 2^", e, " done; groups satisfying hypothesis so far ", nsat, "\n");
od;
Print("DONE 2-groups of order 4..2^", maxe, " satisfying hypothesis=", nsat, "\n");
QUIT;
