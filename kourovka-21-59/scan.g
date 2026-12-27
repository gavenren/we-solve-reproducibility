SizeScreen([250,]);
LoadPackage("ctbllib");
names:=AllCharacterTableNames(IsDuplicateTable,false);;
res:=[];;
for nm in names do
  t:=CharacterTable(nm);
  if t<>fail and Size(t)<10^13 then
    # almost simple: unique minimal normal subgroup, nonabelian simple
    cl:=ClassPositionsOfMinimalNormalSubgroups(t);
    if Length(cl)=1 then
      n:=cl[1];
      if not IsPrimePowerInt(Sum(SizesConjugacyClasses(t){n})) and Sum(SizesConjugacyClasses(t){n})>1 then
        Add(res,[Size(t),SortedList(List(Irr(t),x->x[1])),nm]);
      fi;
    fi;
  fi;
od;
Print("almost-simple-like tables: ",Length(res),"\n");
Sort(res);
for i in [1..Length(res)-1] do
  for j in [i+1..Length(res)] do
    if res[j][1]<>res[i][1] then break; fi;
    if res[j][2]=res[i][2] then Print("SAME: ",res[i][3]," ",res[j][3]," order ",res[i][1],"\n"); fi;
  od;
od;
QUIT;
