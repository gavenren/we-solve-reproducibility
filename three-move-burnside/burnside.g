# Check of Dabkowski-Przytycki: B_L(3) for L = closure of (s1 s2 s3 s4)^10 has order 3^10 < 3^14 = |B(4,3)|.
F := FreeGroup("x1","x2","x3","x4","x5");; x := GeneratorsOfGroup(F);;
# core-group braid action, convention of DP Figure 2: (a,b) -> (a b^-1 a, a) at sigma_i
sig := function(L, i) local a,b,M; a:=L[i]; b:=L[i+1]; M:=ShallowCopy(L); M[i]:=a*b^-1*a; M[i+1]:=a; return M; end;;
L := ShallowCopy(x);;
for r in [1..10] do for i in [1..4] do L := sig(L,i); od; od;
# DP's formula for Q_i
DPQ := List([1..5], i -> x[1]*x[2]^-1*x[3]*x[4]^-1*x[5]*x[1]^-1*x[2]*x[3]^-1*x[4]*x[5]^-1*x[i]*x[5]^-1*x[4]*x[3]^-1*x[2]*x[1]^-1*x[5]*x[4]^-1*x[3]*x[2]^-1*x[1]);;
Print("own Q_i equal DP formula (as free-group words): ", L = DPQ, "\n");
Print("own Q_i lengths: ", List(L, Length), "\n");
# relators of pi_1(M^(2)): Q_i x_i^-1 (i=1..4), x5 = 1
F4 := FreeGroup("x1","x2","x3","x4");; y := GeneratorsOfGroup(F4);;
hom := GroupHomomorphismByImages(F, F4, x, Concatenation(y, [One(F4)]));;
rels := List([1..4], i -> Image(hom, L[i]*x[i]^-1));;
# B(4,3): cubes of all words of length <= 3 in y^{+-1}, then class-3 3-quotient; then certify exponent 3
words := [One(F4)];; all := [];;
for l in [1..3] do words := Concatenation(List(words, w -> List(Concatenation(y, List(y, g->g^-1)), g -> w*g))); Append(all, words); od;
cubes := Set(List(all, w -> w^3));;
Print("number of cube relators: ", Length(cubes), "\n");
B := F4 / cubes;;
eB := EpimorphismPGroup(B, 3, 3);; PB := Image(eB);;
Print("|class-3 quotient| = 3^", Collected(Factors(Size(PB))), "\n");
Print("exponent of that quotient: ", Exponent(PB), "\n");
Print("nilpotency class: ", NilpotencyClassOfGroup(PB), "\n");
# check class 4 quotient equals class 3 (so B(4,3) has class 3 and this is all of it)
eB4 := EpimorphismPGroup(B, 3, 4);; Print("|class-4 quotient| = ", Collected(Factors(Size(Image(eB4)))), "\n");
gens := List(GeneratorsOfGroup(B), g -> Image(eB, g));;
toPB := w -> MappedWord(w, y, gens);;
N := NormalClosure(PB, Subgroup(PB, List(rels, toPB)));;
Print("|B_L(3)| = |B(4,3)|/|N| = 3^", Collected(Factors(Size(PB)/Size(N))), "\n");
Print("relators lie in gamma_3: ", IsSubgroup(LowerCentralSeriesOfGroup(PB)[3], N), "\n");
# negative control: trivial 5-component link = identity braid, relators trivial, group = B(4,3)
# H1(M^(2);Z3): abelian invariants of pi_1 mod 3
Print("abelianisation of pi_1(M^(2)) presentation: ", AbelianInvariants(F4/rels), "\n");
QUIT;
