# Write Cayley tables of all groups of order 2..MAXN (identity = index 0) to tables.txt
MAXN := 20;;
out := OutputTextFile("tables.txt", false);; SetPrintFormattingStatus(out, false);;
for n in [2..MAXN] do
  for i in [1..NrSmallGroups(n)] do
    G := SmallGroup(n, i);; el := Concatenation([One(G)], Filtered(AsList(G), x -> x <> One(G)));;
    AppendTo(out, n, " ", i, "\n");
    for a in el do AppendTo(out, JoinStringsWithSeparator(List(el, b -> String(Position(el, a*b)-1)), " "), "\n"); od;
  od;
od;
CloseStream(out);; QUIT;
