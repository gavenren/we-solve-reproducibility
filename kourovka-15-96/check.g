# Explicit instances of Jiang Yang's construction (arXiv:2611.38799, Thm 2.2 with p=2, m=4)
# answering Kourovka 15.96(a) negatively: 2-generator finite 2-groups B with a splitting
# automorphism of exact order 8 and derived length 1+dl(T).
Build := function(T, v, gens, a)
  local N, tl, nT, pt, perm, tau1, rho, s, fvals, f, used, x, i, B, t, D, g, k, ok, alphaOrd, cent, pairs;
  N := 2^a; tl := AsSSortedList(T); nT := Length(tl);
  pt := function(x, y) return x*nT + Position(tl, y); end;   # x in [0..N-1]
  perm := function(fun) return PermList(List([0..N*nT-1], function(q)
            local x, y; x := QuoInt(q, nT); y := tl[RemInt(q, nT)+1];
            return fun(x, y); end)); end;
  tau1 := perm(function(x,y) return pt((x+1) mod N, y); end);
  rho  := perm(function(x,y) return pt((-x) mod N, y); end);
  # s = tau_1 rho : x -> 1 - x  (as a map on A); orbits {0,1}, {2,-1}
  s := perm(function(x,y) return pt((1-x) mod N, y); end);
  fvals := List([0..N-1], x -> One(T));
  fvals[1] := v;                                  # f(0) = v
  used := [0, 1, N-1, 2, N-2];                     # pairs {±1}, {±2} get value 1
  pairs := Filtered([3..QuoInt(N,2)-1], x -> true);
  for i in [1..Length(gens)] do
    x := pairs[i]; fvals[x+1] := gens[i]; fvals[N-x+1] := gens[i];
  od;
  f := perm(function(x,y) return pt(x, fvals[x+1]*y); end);
  Assert(0, f^rho = f);
  B := Group(tau1, f);
  t := f*s;
  D := DerivedSubgroup(B);
  # order of the automorphism alpha = conjugation by t restricted to B
  alphaOrd := First([1..64], k -> ForAll(GeneratorsOfGroup(B), g -> g^(t^k) = g));
  ok := ForAll([1..3000], i -> IsOne((PseudoRandom(B)*t)^8));
  Print("  |T|=", Size(T), " dl(T)=", DerivedLength(T), " exp(T)=", Exponent(T),
        "  |B|=2^", Log(Size(B),2), " d(B)=", Rank(B/FrattiniSubgroup(B)) ,
        " dl(B)=", DerivedLength(B), " exp(B')=", Exponent(D),
        "  t normalises B: ", ForAll(GeneratorsOfGroup(B), g -> g^t in B),
        "  t^8=1: ", IsOne(t^8), "  |alpha|=", alphaOrd,
        "  (g t)^8=1 for 3000 random g in B: ", ok, "\n");
end;
Print("T = C4:\n");          T := CyclicGroup(IsPermGroup, 4); Build(T, T.1, [T.1], 4);
Print("T = Q8 x C4:\n");     T := Image(IsomorphismPermGroup(DirectProduct(SmallGroup(8,4), CyclicGroup(4))));
v := First(AsList(T), x -> Order(x) = 4); Build(T, v, GeneratorsOfGroup(T), 4);
Print("T = SmallGroup(64,?) of exponent 4, derived length 2, as a further case:\n");
T := Image(IsomorphismPermGroup(First(AllSmallGroups(32), G -> Exponent(G)=4 and DerivedLength(G)=2 and Rank(G/FrattiniSubgroup(G))=2)));
v := First(AsList(T), x -> Order(x) = 4); Build(T, v, MinimalGeneratingSet(T), 4);
QUIT;
