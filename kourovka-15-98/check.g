SizeScreen([200,]);
# Ferudun's counterexample to Kourovka 15.98 (Zenodo 23544530), rebuilt from its definition.
K := GF(64); F4 := GF(4);;
Tr := x -> x + x^4 + x^16;                     # trace F64 -> F4
els := Cartesian(AsList(K), AsList(F4));       # 256 pairs (v,w)
mul := function(a, b) return [a[1]+b[1], a[2]+b[2]+Tr(a[1]*b[1]^2)]; end;;
pos := x -> Position(els, x);;
Assert(0, ForAll(els, e -> Tr(e[1]*e[1]^2) in F4));
rgen := List(Basis(K), v -> PermList(List(els, e -> pos(mul(e, [v, Zero(F4)])))));   # right mult
Append(rgen, List(Basis(F4), w -> PermList(List(els, e -> pos(mul(e, [Zero(K), w]))))));
P := Group(rgen);;
zeta := First(AsList(K), z -> z <> Zero(K) and Order(z) = 9);;
hperm := PermList(List(els, e -> pos([zeta*e[1], zeta^3*e[2]])));;
# h is an automorphism of the multiplication
Assert(0, ForAll([1..300], i -> (function() local a,b; a:=Random(els); b:=Random(els);
   return pos(mul(a,b))^hperm = pos(mul(els[pos(a)^hperm], els[pos(b)^hperm])); end)()));
G0 := ClosureGroup(P, hperm);;
iso := IsomorphismPcGroup(G0);;
G := Image(iso);; P0 := P;; P := Image(iso, P0);;
Print("|P| = ", Size(P), ", |G| = ", Size(G), " = ", Collected(Factors(Size(G))), "\n");
Print("P special: Z(P)=P'=Phi(P) elementary abelian of order ",
  Size(DerivedSubgroup(P)), ": ", Centre(P) = DerivedSubgroup(P) and FrattiniSubgroup(P) = DerivedSubgroup(P)
  and IsElementaryAbelian(Centre(P)), "\n");
x := Image(iso, rgen[1]);;   # right multiplication by a basis vector (v,0), v in F64
Print("x central? ", x in Centre(P), "; |x^P| (= number of commutators [x,P]) = ", Size(ConjugacyClass(P, x)), "\n");
Print("min over noncentral y of |y^P|: ", Minimum(List(Filtered(ConjugacyClasses(P), c -> Size(c) > 1), Size)), "\n");
# Factor groups of U(8) (Sylow 2 of PSU(3,8)) of order 256: none is isomorphic to P
U8 := SylowSubgroup(PSU(3, 8), 2);;
Print("|U(8)| = ", Size(U8), "\n");
Ns := Filtered(NormalSubgroups(U8), N -> Size(N) = 2);;
Print("normal subgroups of order 2 in U(8): ", Length(Ns), "; any quotient iso to P: ",
  ForAny(Ns, N -> IsomorphismGroups(U8/N, P) <> fail), "\n");
# also: no quotient of U(2^n), n = 1..3, of order 256 is isomorphic to P (direct check)
for n in [1..3] do
  U := SylowSubgroup(PSU(3, 2^n), 2);
  if Size(U) < 256 then Print("n=", n, ": |U| = ", Size(U), " < 256\n"); continue; fi;
  Qs := Filtered(NormalSubgroups(U), N -> Size(U)/Size(N) = 256);
  Print("n=", n, ": normal subgroups of index 256: ", Length(Qs), "; iso to P: ",
     ForAny(Qs, N -> IdGroup(U/N) = IdGroup(P)), "\n");
od;
# Formation F = LF(f), f(2) = abelian of exponent dividing 3, f(odd) = all groups.
CentFactor := function(X, A, B)   # centralizer in X of chief factor A/B
  local hom; hom := NaturalHomomorphismByNormalSubgroup(X, B);
  return PreImage(hom, Centralizer(Image(hom), Image(hom, A)));
end;;
InF := function(X)
  local cs, i, Q;
  cs := ChiefSeries(X);
  for i in [1..Length(cs)-1] do
    if (Size(cs[i])/Size(cs[i+1])) mod 2 = 0 then
      Q := X / CentFactor(X, cs[i], cs[i+1]);
      if not (IsAbelian(Q) and 3 mod Exponent(Q) = 0) then return false; fi;
    fi;
  od;
  return true;
end;;
Print("G in F: ", InF(G), "\n");
Ms := List(ConjugacyClassesMaximalSubgroups(G), Representative);;
Print("maximal subgroups (up to conjugacy): ", List(Ms, Size), "; all in F: ", ForAll(Ms, InF), "\n");
# F is subgroup-closed? not needed: minimal non-F means every proper subgroup in F; check all classes of subgroups
subs := List(ConjugacyClassesSubgroups(G), Representative);;
Print("all proper subgroups in F: ", ForAll(Filtered(subs, S -> Size(S) < Size(G)), InF), " (", Length(subs), " classes)\n");
# F-residual: smallest normal N with G/N in F
Nor := NormalSubgroups(G);;
good := Filtered(Nor, N -> InF(G/N));;
res := Intersection(good);;
Print("F-residual = P: ", res = P, "; P is a Sylow 2-subgroup: ", Size(P) = 2^Valuation(Size(G),2), "\n");
QUIT;
