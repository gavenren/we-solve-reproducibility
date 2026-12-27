# Kourovka 15.95: transitive p-group G in which every fixed-point-free element has order p: is exp(G) = p?
# Exhaustive over the transitive groups library for prime-power degrees p^k <= 32 (and 25, 27).
nsat := 0;
for d in [4,8,9,16,25,27,32] do
  p := Factors(d)[1];
  for i in [1..NrTransitiveGroups(d)] do
    G := TransitiveGroup(d, i);
    if IsPGroup(G) then
      fpf := Filtered(List(ConjugacyClasses(G), Representative), g -> NrMovedPoints(g) = d);
      if ForAll(fpf, g -> Order(g) = p) then
        nsat := nsat + 1;
        if Exponent(G) <> p then Print("COUNTEREXAMPLE degree ", d, " number ", i, " exp=", Exponent(G), "\n"); fi;
      fi;
    fi;
  od;
  Print("degree ", d, " done; satisfying hypothesis so far ", nsat, "\n");
od;
Print("DONE satisfying=", nsat, "\n");
QUIT;
