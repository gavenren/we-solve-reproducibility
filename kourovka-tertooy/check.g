SizeScreen([200,]);
# ---- Kourovka 20.28: G = <SL(2,p), x> with x = lambda*I, lambda^2 = -1, for p = 5, 13 ----
for p in [5, 13] do
  F := GF(p); H := SL(2, p);
  lam := First(Elements(F), l -> l^2 = -One(F));
  xx := lam * One(H);
  G := ClosureGroup(H, xx);
  csG := Set(List(ConjugacyClasses(G), Size));
  csH := Set(List(ConjugacyClasses(H), Size));
  Print("20.28 p=", p, ": |H|=", Size(H), " |G|=", Size(G), " cs(G)=cs(H): ", csG = csH,
        " cs=", csH, "\n");
  Print("   H perfect: ", IsPerfectGroup(H), "; H/Z(H) simple: ", IsSimpleGroup(H/Centre(H)),
        "; |Z(H)|=", Size(Centre(H)), "\n");
  # H(L) for L = PSL(2,p) is SL(2,p) when p>3, p<>9 (Schur multiplier C2): compare with SchurCover
  # H perfect, Z(H) central of order |M(L)| and H/Z(H) = L  ==>  H is the universal cover H(L)
  Print("   Schur multiplier of PSL(2,p): ", AbelianInvariantsMultiplier(PSL(2,p)),
        "; H/Z(H) iso PSL(2,p): ", IsomorphismGroups(H/Centre(H), PSL(2,p)) <> fail, "\n");
  # G = H x A would force |A|=2 and Z(G) elementary abelian of order 4; but Z(G) has an element of order 4
  Print("   Z(G) = ", StructureDescription(Centre(G)), "; exponent ", Exponent(Centre(G)),
        "; Z(H x C2) has exponent 2, so G is not H x A\n");
od;

# ---- Kourovka 10.27(a) ----
CheckD := function(G, t)
  local tG, prods, D, CDt;
  tG := AsList(ConjugacyClass(G, t));
  prods := Set(Filtered(ListX(tG, tG, \*), y -> Order(y) = 2));
  D := Union(Set(tG), prods);
  if Intersection(D, AsList(PCore(G, 2))) <> [] then return fail; fi;
  CDt := Filtered(D, d -> d*t = t*d);
  if not ForAll(CDt, d -> t in PCore(Centralizer(G, d), 2)) then return fail; fi;
  return [Length(tG), Length(D)];
end;
A5 := AlternatingGroup(5); C2 := CyclicGroup(IsPermGroup, 2);
G := DirectProduct(A5, C2);
t := Image(Embedding(G,1), (1,2)(3,4)) * Image(Embedding(G,2), GeneratorsOfGroup(C2)[1]);
Print("10.27(a) A5 x C2: |t^G|, |D| = ", CheckD(G, t), "\n");
# search all groups of order <= 120 for counterexamples (hypotheses hold, D <> t^G)
found := [];
for n in [2..120] do
  if n mod 2 = 1 then continue; fi;
  for i in [1..NumberSmallGroups(n)] do
    K := SmallGroup(n, i);
    for cl in ConjugacyClasses(K) do
      r := Representative(cl);
      if Order(r) <> 2 then continue; fi;
      res := CheckD(K, r);
      if res <> fail and res[1] <> res[2] then Add(found, [n, i]); fi;
    od;
  od;
od;
Print("10.27(a) counterexamples among groups of order <= 120: ", found, "\n");
QUIT;
