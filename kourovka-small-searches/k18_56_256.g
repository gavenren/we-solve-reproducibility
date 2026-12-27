# Kourovka 18.56, order 256. Cheap necessary filter first: every cyclic subgroup <g>
# (g over conjugacy class representatives) has index <= 2 over its core; survivors get the full test.
nfilt := 0; nsat := 0;
for i in [1..NrSmallGroups(256)] do
  G := SmallGroup(256, i);
  if ForAll(ConjugacyClasses(G), c -> Index(Subgroup(G, [Representative(c)]), Core(G, Subgroup(G, [Representative(c)]))) <= 2) then
    nfilt := nfilt + 1;
    if ForAll(ConjugacyClassesSubgroups(G), c -> Index(Representative(c), Core(G, Representative(c))) <= 2) then
      nsat := nsat + 1;
      if not ForAny(ConjugacyClassesSubgroups(G), c -> Index(G, Representative(c)) = 4 and IsAbelian(Representative(c))) then
        Print("COUNTEREXAMPLE ", IdGroup(G), "\n");
      fi;
    fi;
  fi;
  if IdGroup(G)[2] mod 5000 = 0 then Print("at ", IdGroup(G), " passed cyclic filter ", nfilt, " satisfying ", nsat, "\n"); fi;
od;
Print("DONE order 256: passed cyclic filter=", nfilt, " satisfying hypothesis=", nsat, "\n");
QUIT;
