Read("check.g");
# The installed SmallGrp library covers orders <= 1000 here.
# Every nonsolvable group of order <= 1000 has a nonabelian simple composition factor
# among A5 (60), PSL(2,7) (168), A6 (360), PSL(2,8) (504), PSL(2,11) (660),
# so its order is divisible by one of these.
orders := Filtered([1..1000], n -> ForAny([60,168,360,504,660], s -> n mod s = 0));
ngroups := 0; nbad := 0;
for n in orders do
  for G in AllSmallGroups(n, IsSolvableGroup, false) do
    ngroups := ngroups + 1;
    if Length(CheckGroup(G, Concatenation("SmallGroup(", String(IdGroup(G)), ")"))) > 0 then nbad := nbad + 1; fi;
  od;
  Print("order ", n, " done; nonsolvable so far ", ngroups, "\n");
od;
Print("DONE nonsolvable_groups=", ngroups, " counterexamples=", nbad, "\n");
QUIT;
