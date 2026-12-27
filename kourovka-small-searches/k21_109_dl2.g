# Kourovka 21.109, metabelian nonabelian groups (dl = 2): the bound needs |Cod(G)| >= 3.
# Linear characters have codegree equal to their order, so if G/G' is not an elementary abelian
# p-group, the linear characters alone give >= 3 codegrees. Otherwise the character table is computed.
Cod := G -> Set(Irr(G), chi -> Size(G) / (Size(KernelOfCharacter(chi)) * chi[1]));
skip := [512, 768]; tested := 0; full := 0;
# Groups are generated one at a time (SmallGroup(n, i)) to keep memory bounded.
minord := Int(ARGV_MIN);
for n in Difference([minord..1000], skip) do
  for i in [1..NrSmallGroups(n)] do
    G := SmallGroup(n, i);
    if not IsAbelian(G) and DerivedLength(G) = 2 then
      tested := tested + 1;
      ai := AbelianInvariants(G);
      if Length(Set(ai)) = 1 and IsPrimeInt(ai[1]) then
        full := full + 1;
        if Length(Cod(G)) < 3 then Print("COUNTEREXAMPLE ", IdGroup(G), "\n"); fi;
      fi;
    fi;
  od;
  if n mod 100 = 0 then Print("order ", n, " done; dl=2 groups ", tested, ", needing Irr ", full, "\n"); fi;
od;
Print("DONE orders ", minord, "..1000 except ", skip, ": dl=2 groups tested=", tested, " (character table needed for ", full, ")\n");
QUIT;
