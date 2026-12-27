# Kourovka 14.44: G = AB with gcd(|A|,|B|) = 1  =>  k(G) <= k(A) k(B).
# Then A, B are Hall subgroups for complementary prime sets; for each split of the primes
# we test every pair of conjugacy classes of subgroups of the two orders with |A||B| = |G|
# (|A||B| = |G| with coprime orders always gives G = AB, since |AB| = |A||B|/|A cap B|).
minord := Int(ARGV_MIN); maxord := Int(ARGV_ORD); skip := [512, 768];
npairs := 0; worst := 0;
for n in Difference([Maximum(2,minord)..maxord], skip) do
  ps := Set(Factors(n));
  if Length(ps) >= 2 then
    for G in AllSmallGroups(n) do
      kG := NrConjugacyClasses(G);
      for S in Combinations(ps) do
        if Length(S) > 0 and Length(S) < Length(ps) and ps[1] in S then
          a := Product(List(S, p -> p^Number(Factors(n), q -> q = p)));
          if IsSolvableGroup(G) then
            As := [HallSubgroup(G, S)]; Bs := [HallSubgroup(G, Difference(ps, S))];
          else
            cl := List(ConjugacyClassesSubgroups(G), Representative);
            As := Filtered(cl, H -> Size(H) = a); Bs := Filtered(cl, H -> Size(H) = n / a);
          fi;
          for A in As do for B in Bs do
            npairs := npairs + 1;
            r := kG / (NrConjugacyClasses(A) * NrConjugacyClasses(B));
            if r > worst then worst := r; Print("new max ratio ", r, " at ", IdGroup(G), " |A|=", a, "\n"); fi;
            if r > 1 then Print("COUNTEREXAMPLE ", IdGroup(G), " |A|=", a, "\n"); fi;
          od; od;
        fi;
      od;
    od;
  fi;
  if n mod 50 = 0 then Print("order ", n, " done; pairs ", npairs, "\n"); fi;
od;
Print("DONE orders ", minord, "..", maxord, " except ", skip, " (A,B) pairs tested=", npairs, " max k(G)/(k(A)k(B))=", worst, "\n");
QUIT;
