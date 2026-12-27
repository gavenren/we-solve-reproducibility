# List the equality cases dl(G) = |Cod(G)| - 1 with dl(G) >= 3, order <= 1000 (except 512, 768).
Cod := G -> Set(Irr(G), chi -> Size(G) / (Size(KernelOfCharacter(chi)) * chi[1]));
for n in Difference([1..1000], [512, 768]) do
  for G in AllSmallGroups(n, IsSolvableGroup, true) do
    if DerivedLength(G) >= 3 and Length(Cod(G)) = DerivedLength(G) + 1 then
      Print(IdGroup(G), " dl=", DerivedLength(G), " Cod=", Cod(G), " ", StructureDescription(G), "\n");
    fi;
  od;
od;
QUIT;
