# Kourovka 21.109: dl(G) <= |Cod(G)| - 1 for finite solvable G, cod(chi) = [G:ker chi]/chi(1).
Cod := G -> Set(Irr(G), chi -> Size(G) / (Size(KernelOfCharacter(chi)) * chi[1]));
minord := Int(ARGV_MIN); maxord := Int(ARGV_ORD); skip := [512, 768];
tested := 0; tight := 0;
for n in Difference([minord..maxord], skip) do
  for G in AllSmallGroups(n, IsSolvableGroup, true) do
    if DerivedLength(G) >= 3 then
      tested := tested + 1;
      c := Length(Cod(G));
      if DerivedLength(G) > c - 1 then Print("COUNTEREXAMPLE ", IdGroup(G), " dl=", DerivedLength(G), " |Cod|=", c, "\n"); fi;
      if DerivedLength(G) = c - 1 then tight := tight + 1; fi;
    fi;
  od;
  if n mod 32 = 0 then Print("order ", n, " done; dl>=3 groups tested ", tested, ", tight ", tight, "\n"); fi;
od;
Print("DONE orders ", minord, "..", maxord, " except ", skip, " dl>=3 groups tested=", tested, " equality cases=", tight, "\n");
QUIT;
