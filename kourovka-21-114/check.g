# Kourovka 21.114: weakly ab-maximal groups G ([H:H'] <= [G:G'] for all H <= G) among small groups.
abi := H -> Size(H)/Size(DerivedSubgroup(H));;
wam := function(G) local a, c; a := abi(G);
  for c in ConjugacyClassesSubgroups(G) do if abi(Representative(c)) > a then return false; fi; od;
  return true; end;;
for n in [8, 16, 32, 64, 27, 81, 243, 125, 625, 343] do
  cnt := 0;; nonab := 0;; dl := [];;
  for i in [1..NrSmallGroups(n)] do
    G := SmallGroup(n, i);;
    if not IsAbelian(G) and wam(G) then nonab := nonab + 1; Add(dl, DerivedLength(G)); fi;
  od;
  Print("order ", n, ": ", NrSmallGroups(n), " groups, nonabelian weakly ab-maximal: ", nonab, ", derived lengths: ", Collected(dl), "\n");
od;
QUIT;
