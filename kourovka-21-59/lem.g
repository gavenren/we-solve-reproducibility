SizeScreen([250,]);
LoadPackage("ctbllib");
# Lemma 2.1 check: the diagonal automorphism of PSL_l(q), l prime dividing q-1, moves exactly l classes (one orbit).
for pr in [["L3(4)","L3(4).3"],["L3(7)","L3(7).3"],["L3(13)","L3(13).3"],["L3(16)","L3(16).3"],["L3(19)","L3(19).3"],["L3(25)","L3(25).3"]] do
  s:=CharacterTable(pr[1]); g:=CharacterTable(pr[2]);
  if s=fail or g=fail then Print(pr," not in library\n"); continue; fi;
  f:=GetFusionMap(s,g);
  if f=fail then f:=FusionConjugacyClasses(s,g); fi;
  orb:=List(Set(f),i->Number(f,x->x=i));
  Print(pr,": classes of S = ",NrConjugacyClasses(s),", orbit lengths >1: ",Filtered(orb,x->x>1),"\n");
od;
QUIT;
