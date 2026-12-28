for p in [5,7,11,13,17,19,23,29,31,37,41,43,47] do
  t:=CharacterTable(SL(2,p));; degs:=List(Irr(t),x->x[1]);; d:=Minimum(degs{[2..Length(degs)]});
  Print("p=",p," min nontrivial degree=",d," (p-1)/2=",(p-1)/2,"\n");
od;
QUIT;
