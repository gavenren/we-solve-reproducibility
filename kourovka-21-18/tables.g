# Export multiplication tables of all nonabelian groups of order <= 24 (element 1 = identity).
out := OutputTextFile("tables.txt", false); SetPrintFormattingStatus(out, false);
for n in [1..24] do for i in [1..NrSmallGroups(n)] do
  G := SmallGroup(n, i);
  if not IsAbelian(G) then
    el := AsSSortedList(G);
    T := List(el, x -> List(el, y -> Position(el, x*y) - 1));
    PrintTo(out, n, " ", i, " ", T, "\n");
  fi;
od; od;
CloseStream(out); QUIT;
